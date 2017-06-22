#    This program is free software; you can redistribute it and/or modify
#    it under the terms of the GNU General Public License as published by
#    the Free Software Foundation; either version 2 of the License, or
#    (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU General Public License for more details.
#
#    You should have received a copy of the GNU General Public License along
#    with this program; if not, write to the Free Software Foundation, Inc.,
#    51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
#
# (C) 2017 - clime <clime@redhat.com>

"""
Tool to generate review from a COPR build.
"""

from __future__ import print_function

import urllib
import json
import sys
import re
import os
import subprocess

from url_bug import UrlBug
from review_error import ReviewError
from review_dirs import ReviewDirs

COPR_API_URL_TEMPLATE = 'https://copr.fedoraproject.org/api/coprs/build/{}/'


class CoprBug(UrlBug):
    """ This class is used for running review on a COPR build """

    def __init__(self, build_id):
        """ Constructor.
        :arg build_id, id of COPR build
        """
        self.build_id = build_id
        self.build_data = self.get_build_data()
        url = self.get_location()
        UrlBug.__init__(self, url)

        self.pubkey_url = None
        self.pubkey = None

        self.rpm_urls = None
        self.copr_build_dir = os.path.join(
            os.getcwd(), 'copr-build-' + build_id)

        try:
            os.makedirs(self.copr_build_dir)
        except:
            pass

        self.dir = self.copr_build_dir
        ReviewDirs.startdir = self.dir
        os.chdir(self.dir)

    def find_urls(self):
        """ Retrieve the page and parse srpm, rpm and spec url. """
        # pylint: disable=bare-except
        self.log.info('Getting .spec, .srpm, .rpm, and pubkey.gpg urls...')
        try:
            self.find_srpm_url()
            self.log.info("  --> SRPM url: " + self.srpm_url)
            self.find_spec_url()
            self.log.info("  --> Spec url: " + self.spec_url)
            self.find_rpm_urls()
            self.log.info("  --> RPM urls: " + ' '.join(self.rpm_urls))
            self.find_pubkey_url()
            self.log.info("  --> Public key url: " + self.pubkey_url)
        except ReviewError as fre:
            raise fre
        except:
            self.log.debug('build link parse error', exc_info=True)
            self.log.error('Cannot find usable urls here.')
            return False
        return True

    def find_pubkey_url(self):
        """ Get url of pubkey, rpms are signed with """
        self.pubkey_url = self.build_data['results'] + '/pubkey.gpg'

    def find_rpm_urls(self):
        """ Get rpm urls for the build"""
        urls = self._find_urls_by_ending('.rpm')
        filtered_urls = []
        for url in urls:
            if not re.match(r'.*.src.rpm$', url):
                filtered_urls.append(url)
        if len(filtered_urls) == 0:
            raise self.BugError('Cannot find rpm URL')
        self.rpm_urls = filtered_urls

    def do_download_files(self):
        """ Download all the necessary files """
        self.log.info('Downloading .spec, .srpm, .rpm, and pubkey...')
        if not self.srpm_file:
            self.do_download_srpm()
        if not self.spec_file:
            self.do_download_spec()
        self.do_download_rpms()
        self.do_download_pubkey()
        return True

    def do_download_rpms(self):
        """
        Download the rpms extracted from the page to cwd.
        Raises IOError.
        """
        for rpm_url in self.rpm_urls:
            rpm_name = os.path.basename(rpm_url)
            rpm_path = os.path.join(self.copr_build_dir, rpm_name)
            self.urlretrieve(rpm_url, rpm_path)

    def do_download_pubkey(self):
        """
        Download pubkey that downloaded rpms were signed with and also
        dearmor it for further use.
        Raises IOError.
        """
        pubkey_path = os.path.join(
            self.copr_build_dir, 'pubkey.gpg')
        self.urlretrieve(self.pubkey_url, pubkey_path)
        cmd = ['gpg2', '--dearmor']
        pubkey_in = open(pubkey_path, 'r')
        process = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stdin=pubkey_in)
        stdout, _ = process.communicate()
        if process.returncode != 0:
            print("Could not dearmor public key. Exiting.", sys.stderr)
            sys.exit(1)
        self.pubkey = stdout

    def get_build_data(self):
        """ Fetch build data from COPR and return them as json """
        build_data_file = urllib.urlopen(
            COPR_API_URL_TEMPLATE.format(self.build_id))
        return json.load(build_data_file)

    def get_location(self):
        """ Get COPR build URI """
        if self.build_data['status'] != 'succeeded':
            print("Build was not successful. Exiting.", sys.stderr)
            sys.exit(1)

        for chroot, url in self.build_data['results_by_chroot'].items():
            if 'rawhide' in chroot:
                break
        return url

    def check_options(self):  # pylint: disable=R0201
        ''' Raise error if Settings combination is invalid. '''
        UrlBug.do_check_options('--copr-build', ['other_bz', 'url'])

# vim: set expandtab ts=4 sw=4:

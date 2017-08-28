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
#COPR_API_URL_TEMPLATE = 'http://localhost:8080/api/coprs/build/{}/'


class CoprBug(UrlBug):
    """ This class is used for running review on a COPR build """

    def __init__(self, build_id):
        """ Constructor.
        :arg build_id: numeric id of COPR build or direct build uri
        """
        if build_id.startswith('http://') or \
               build_id.startswith('https://'):
            uri = build_id
        else:
            uri = self.get_location(build_id)

        UrlBug.__init__(self, uri)
        self.rpm_urls = None

        build_numeric_id = self.get_build_numeric_id(uri)
        self.copr_build_dir = os.path.join(
            os.getcwd(), 'copr-build-' + build_numeric_id)
        try:
            os.makedirs(self.copr_build_dir)
        except:
            self.log.error("Build directory cannot be created or exists already.")
            sys.exit(1)

        self.dir = self.copr_build_dir
        ReviewDirs.startdir = self.dir
        os.chdir(self.dir)

    def find_urls(self):
        """ Retrieve the page and parse srpm, rpm and spec url. """
        # pylint: disable=bare-except
        self.log.info('Getting .spec, .srpm, .rpm')
        try:
            self.find_srpm_url()
            self.log.info("  --> SRPM url: " + self.srpm_url)
            self.find_spec_url()
            self.log.info("  --> Spec url: " + self.spec_url)
            self.find_rpm_urls()
            self.log.info("  --> RPM urls: " + ' '.join(self.rpm_urls))
        except ReviewError as fre:
            raise fre
        except:
            self.log.debug('build link parse error', exc_info=True)
            self.log.error('Cannot find usable urls here.')
            return False
        return True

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
        self.log.info('Downloading .spec, .srpm, .rpm')
        if not self.srpm_file:
            self.do_download_srpm()
        if not self.spec_file:
            self.do_download_spec()
        self.do_download_rpms()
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

    def get_build_numeric_id(self, uri):
        uri_last_part = os.path.basename(uri.strip('/'))
        match = re.match(r'(\d+)-.+', uri_last_part)
        if not match:
            self.log.error("Invalid build uri: {}.".format(uri))
            sys.exit(1)
        return match.group(1).lstrip('0')

    def get_build_data(self, build_id):
        """ Fetch build data from COPR and return them as json """
        build_data_file = urllib.urlopen(
            COPR_API_URL_TEMPLATE.format(build_id))
        return json.load(build_data_file)

    def get_location(self, build_id):
        """ Get COPR build URI """
        build_data = self.get_build_data(build_id)

        if build_data['status'] != 'succeeded':
            self.log.error("Build was not successful. Exiting.")
            sys.exit(1)

        fedora_chroots = filter(
            lambda pair: pair[0].startswith('fedora'),
            build_data['results_by_chroot'].items())

        if not fedora_chroots:
            self.log.error("No Fedora chroot found in the build. Exiting.")
            sys.exit(1)

        for chroot, uri in fedora_chroots:
            if chroot.startswith('fedora-rawhide'):
                return uri

        return uri

    def check_options(self):  # pylint: disable=R0201
        ''' Raise error if Settings combination is invalid. '''
        UrlBug.do_check_options('--copr-build', ['other_bz', 'url'])

# vim: set expandtab ts=4 sw=4:

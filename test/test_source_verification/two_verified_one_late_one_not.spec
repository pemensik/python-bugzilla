Name:           two_verified_one_late_one_not
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case two_verified_one_late_one_not

License:        GPLv2+
Source:         first.tar.gz
Source2:        second.tar.gz
Source3:        third.tar.gz
Source4:        first.tar.gz.asc
Source5:        second.tar.gz.asc
Source6:        keys.gpg

BuildArch:      noarch
BuildRequires:  gnupg2

%description
This tests that a package with two separate problems leaves the source
verification check pending with a note that mentions both problems, that one
gpgverify call first in prep doesn't mask another that is too late, and that
the note for a single unverified source is correct.

%prep
%{gpgverify} --keyring='%{SOURCE6}' --signature='%{SOURCE4}' --data='%{SOURCE0}'
%setup
%{gpgverify} --keyring='%{SOURCE6}' --signature='%{SOURCE5}' --data='%{SOURCE2}'

%build

%install

%files


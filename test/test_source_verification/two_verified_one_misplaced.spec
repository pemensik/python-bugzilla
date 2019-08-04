Name:           two_verified_one_misplaced
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case two_verified_one_misplaced

License:        GPLv2+
Source:         first.tar.gz
Source2:        second.tar.gz
Source3:        first.tar.gz.asc
Source4:        second.tar.gz.asc
Source5:        keys.gpg

BuildArch:      noarch
BuildRequires:  gnupg2

%description
This tests that a package that calls gpgverify both from prep and from another
section leaves the source verification check pending with an appropriate note.

%prep
%{gpgverify} --keyring='%{SOURCE5}' --signature='%{SOURCE3}' --data='%{SOURCE0}'
%setup

%build

%install
%{gpgverify} --keyring='%{SOURCE5}' --signature='%{SOURCE4}' --data='%{SOURCE2}'

%files


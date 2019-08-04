Name:           two_verified_correctly
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case two_verified_correctly

License:        GPLv2+
Source:         first.tar.gz
Source2:        second.tar.gz
Source3:        first.tar.gz.asc
Source4:        second.tar.gz.asc
Source5:        keys.gpg

BuildArch:      noarch
BuildRequires:  gnupg2

%description
This tests that a package with two correctly verified tarballs passes the
source verification check, and that macros are recognized both with and without braces.

%prep
%gpgverify --keyring='%SOURCE5' --signature='%SOURCE3' --data='%SOURCE0'
%{gpgverify} --keyring='%{SOURCE5}' --signature='%{SOURCE4}' --data='%{SOURCE2}'
%setup

%build

%install

%files


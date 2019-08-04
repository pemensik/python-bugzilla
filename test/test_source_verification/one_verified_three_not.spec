Name:           one_verified_three_not
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case one_verified_three_not

License:        GPLv2+
Source:         first.tar.gz
Source2:        second.tar.gz
Source3:        third.tar.gz
Source4:        fourth.tar.gz
Source5:        first.tar.gz.asc
Source6:        keys.gpg

BuildArch:      noarch
BuildRequires:  gnupg2

%description
This tests that a package with several unverified sources leaves the source
verification check pending with a note that lists the unverified sources.

%prep
%{gpgverify} --keyring='%{SOURCE6}' --signature='%{SOURCE5}' --data='%{SOURCE0}'
%setup

%build

%install

%files


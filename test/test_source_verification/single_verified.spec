Name:           single_verified
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case single_verified

License:        GPLv2+
Source:         %{name}-%{version}.tar.gz
Source2:        %{name}-%{version}.tar.gz.asc
Source3:        keys.gpg

BuildArch:      noarch
BuildRequires:  gnupg2

%description
This tests that a package with a single correctly verified tarball passes the
source verification check, and that a comment is not mistaken for a command
before the source verification.

%prep
# A comment here is not a problem.
%{gpgverify} --keyring='%{SOURCE3}' --signature='%{SOURCE2}' --data='%{SOURCE0}'
%setup

%build

%install

%files


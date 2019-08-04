Name:           misplaced_verification
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case misplaced_verification

License:        GPLv2+
Source:         %{name}-%{version}.tar.gz
Source2:        %{name}-%{version}.tar.gz.asc
Source3:        keys.gpg

BuildArch:      noarch
BuildRequires:  gnupg2

%description
This tests that a package that calls gpgverify only from the wrong section
leaves the source verification check pending with an appropriate note.

%prep
%setup

%build
%{gpgverify} --keyring='%{SOURCE3}' --signature='%{SOURCE2}' --data='%{SOURCE0}'

%install

%files


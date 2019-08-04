Name:           late_verification
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case late_verification

License:        GPLv2+
Source:         %{name}-%{version}.tar.gz
Source2:        %{name}-%{version}.tar.gz.asc
Source3:        keys.gpg

BuildArch:      noarch
BuildRequires:  gnupg2

%description
This tests that a package that calls gpgverify after setup leaves the source
verification check pending with an appropriate note.

%prep
%setup
%{gpgverify} --keyring='%{SOURCE3}' --signature='%{SOURCE2}' --data='%{SOURCE0}'

%build

%install

%files


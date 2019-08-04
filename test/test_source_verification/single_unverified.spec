Name:           single_unverified
Version:        1
Release:        1%{?dist}
Summary:        CheckSourceVerification test case single_unverified

License:        GPLv2+
Source:         %{name}-%{version}.tar.gz

BuildArch:      noarch

%description
This tests that a package that doesn't call gpgverify leaves the source
verification check pending with an appropriate note.

%prep
%setup

%build

%install

%files


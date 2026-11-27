Summary:	A generic C++ template library for sparse, dense and skyline matrices
Name:		gmm
Version:	5.6
Release:	1
License:	LGPL v2+
Group:		Development/Libraries
Source0:	https://download-mirror.savannah.gnu.org/releases/getfem/stable/%{name}-%{version}.tar.gz
# Source0-md5:	7c360fdab6699c798dc95fc948224559
URL:		https://getfem.org/
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A generic C++ template library for sparse, dense and skyline matrices.

%package devel
Summary:	A generic C++ template library for sparse, dense and skyline matrices
Group:		Development/Libraries

%description devel
A generic C++ template library for sparse, dense and skyline matrices.

%prep
%setup -q

%build
%configure

%install
rm -rf $RPM_BUILD_ROOT
%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files devel
%defattr(644,root,root,755)
%{_includedir}/gmm

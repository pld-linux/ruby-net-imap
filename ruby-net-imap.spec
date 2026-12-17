%define	pkgname	net-imap
Summary:	Ruby client api for Internet Message Access Protocol
Name:		ruby-net-imap
Version:	0.6.9
Release:	1
License:	Ruby or BSD-2-Clause
Group:		Development/Languages
Source0:	https://rubygems.org/downloads/%{pkgname}-%{version}.gem
# Source0-md5:	71c5ca5d65acbc4583d3128b6e4bdbf5
URL:		https://github.com/ruby/net-imap
BuildRequires:	rpm-rubyprov
BuildRequires:	rpmbuild(macros) >= 1.665
Requires:	ruby-date
Requires:	ruby-net-protocol
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Ruby client api for Internet Message Access Protocol.

%prep
%setup -q -n %{pkgname}-%{version}

%build
%__gem_helper spec

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{ruby_vendorlibdir},%{ruby_specdir}}
cp -a lib/* $RPM_BUILD_ROOT%{ruby_vendorlibdir}
cp -p %{pkgname}-%{version}.gemspec $RPM_BUILD_ROOT%{ruby_specdir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md LICENSE.txt
%{ruby_vendorlibdir}/net/imap.rb
%{ruby_vendorlibdir}/net/imap
%{ruby_specdir}/%{pkgname}-%{version}.gemspec

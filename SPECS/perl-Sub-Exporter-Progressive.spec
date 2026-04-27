Name:           perl-Sub-Exporter-Progressive
Version:        0.001013
Release:        1%{?dist}
Summary:        Only use Sub::Exporter if you need it
Summary(ru):    Использовать Sub::Exporter только при необходимости

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Sub-Exporter-Progressive
Source0:        https://cpan.metacpan.org/modules/by-module/Sub/Sub-Exporter-Progressive-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Sub::Exporter)

Requires:       perl(Carp)
Requires:       perl(Exporter) >= 5.58
Requires:       perl(Sub::Exporter)

%{?perl_default_filter}

%description
Sub::Exporter is powerful but can add runtime overhead. This module is a wrapper
that lets users fall back to Exporter for simple export selection, while
automatically using Sub::Exporter when advanced features (such as renaming
exports) are requested.

%description -l ru
Sub::Exporter очень мощный модуль, но он может добавлять накладные расходы во
время выполнения. Этот модуль — обёртка, которая позволяет использовать обычный
Exporter для простого выбора экспортируемых символов и автоматически задействует
Sub::Exporter при запросе расширенных возможностей (например, переименование
экспортов).

%prep
%autosetup -n Sub-Exporter-Progressive-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor

%make_build

%install
make pure_install DESTDIR=%{buildroot}

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

find %{buildroot} -type f -name perllocal.pod -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.001013-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

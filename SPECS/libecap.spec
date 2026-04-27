Summary:        Библиотека eCAP для интеграции с прокси-серверами и другими сетевыми приложениями / eCAP library for integration with proxy servers and other network applications
Name:           libecap
Packager:       ООО "НАЙС СОФТ ГРУПП" 5024245440 <niceos@ncsgp.ru>
Group:          Разработка/Библиотеки
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://niceos.ru/package/%{name}
Release:        1%{?dist}
Version:        1.0.1
License:        BSD
URL:            http://www.e-cap.org

Source0:        http://www.e-cap.org/archive/%{name}-%{version}.tar.gz
%description
----
Библиотека libecap предоставляет интерфейс для расширения возможностей кэширования и фильтрации веб-трафика. Она позволяет разработчикам создавать модули, которые могут взаимодействовать с различными прокси-серверами и другими сетевыми приложениями для улучшения производительности и безопасности сети.
----

%package devel
Summary:        Разработка приложений с использованием библиотеки libecap / Development files for libecap library
Requires:       %{name} = %{version}-%{release}

%description devel
----
Файлы для разработки приложений, использующих библиотеку libecap
----
%prep
%autosetup -p1

%build
%configure
%make_build

%install
%make_install %{?_smp_mflags}
rm %{buildroot}%{_libdir}/libecap.a

%clean
rm -rf %{buildroot}/*

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_libdir}/libecap.so.*

%files devel
%defattr(-,root,root)
%{_libdir}/libecap.so
%{_libdir}/pkgconfig/libecap.pc
%{_includedir}/libecap


%changelog
* Mon Mar 31 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 1.0.1-1
- Первая сборка для libecap
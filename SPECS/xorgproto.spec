%bcond_with 32bit

Name:           xorgproto
Version:        2024.1
Release:        1%{?dist}
Summary:        Protocols and header files for the X Window System
Summary(ru):    Протоколы и заголовочные файлы для X Window System
License:        MIT
URL:            https://xorg.freedesktop.org
Source0:        https://xorg.freedesktop.org/archive/individual/proto/xorgproto-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  util-macros
Requires:       util-macros

Provides:       proto
Provides:       xorg-x11-proto-devel

%description
xorgproto provides the X11 core protocol and extension protocol header files
used by X.Org and X11-related projects. It includes the specifications and
header files for many X extensions such as X11, XKB, Xinerama, and others.

%description -l ru
Пакет xorgproto содержит набор протоколов и расширений, используемых в X Window
System. Эти протоколы необходимы для разработки и работы программного
обеспечения, взаимодействующего с X-сервером. Включает в себя спецификации для
различных расширений, таких как X11, XKB, Xinerama и других.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q

%build
%meson -D legacy=true
%meson_build

%if %{with 32bit}
%meson32 -D legacy=true
%meson32_build
%endif

%install
%meson_install

%if %{with 32bit}
# RU: Оригинальная логика установки 32-bit .pc файлов сохранена, но приведена к более читаемому виду.
# EN: Original 32-bit .pc install logic is preserved, reformatted for readability.
pushd build32
mkdir -pv /root/rpmbuild/BUILDROOT/%{NAME}-%{VERSION}-%{RELEASE}.x86_64/usr/lib32/pkgconfig
DESTDIR=$PWD/DESTDIR ninja install
cp -v $PWD/DESTDIR/usr/share/pkgconfig/*.pc %{buildroot}/usr/lib32/pkgconfig/
rm -rf DESTDIR
popd
%endif

mv -v %{buildroot}%{_prefix}/share/doc/xorgproto{,-%{version}}

%files
%doc %{_prefix}/share/doc/xorgproto-%{version}
%{_includedir}/GL
%{_includedir}/X11
/usr/share/pkgconfig/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 2024.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)

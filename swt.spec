Name:		swt
Version:	1.0
Release:	3
Summary:	SWT widget toolkit on Qt 6
Group:		Development/Java
License:	EPL-2.0
URL:		https://www.eclipse.org/swt/
Source0:	swt-%{version}.tar.xz

BuildRequires:	clang
BuildRequires:	java-current-devel
BuildRequires:	javapackages-filesystem
BuildRequires:	make
BuildRequires:	pkgconfig(Qt6Widgets)
BuildRequires:	pkgconfig(Qt6Svg)
BuildRequires:	pkgconfig(Qt6WebEngineWidgets)
Requires:	java-current
Requires:	javapackages-filesystem

%description
SWT controls drawn by Qt 6 widgets. SWT.getPlatform() returns "qt".
The native library shares one QApplication with the OpenJDK Qt look
and feel, whichever side creates it first. GTK is not used.
The Browser widget is a Qt WebEngine view.

%prep
%setup -q

%build
export JAVA_HOME=%{_jvmdir}/java-openjdk
make CXXFLAGS="%{build_cxxflags} -fPIC -std=c++17 -Wall -Wextra -Wno-unused-parameter -pthread"

%install
export JAVA_HOME=%{_jvmdir}/java-openjdk
make install DESTDIR=%{buildroot} LIBDIR=%{_libdir} JAVADIR=%{_javadir}

%files
%license LICENSE
%{_javadir}/swt.jar
%{_libdir}/libswt-qt.so

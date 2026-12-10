Name:		kissfft
Version:	131.2.0
Release:	1
Summary:	Simple mixed-radix Fast Fourier Transform library
License:	BSD
Group:		System/Libraries
URL:		https://github.com/mborgerding/kissfft
Source0:	https://github.com/mborgerding/kissfft/archive/refs/tags/%{version}.tar.gz#/kissfft-%{version}.tar.gz

BuildSystem:	cmake
BuildOption:	-DKISSFFT_DATATYPE=float
BuildOption:	-DKISSFFT_OPENMP:BOOL=OFF
BuildOption:	-DKISSFFT_PKGCONFIG:BOOL=ON
BuildOption:	-DKISSFFT_STATIC:BOOL=OFF
BuildOption:	-DKISSFFT_TEST:BOOL=OFF
BuildOption:	-DKISSFFT_TOOLS:BOOL=OFF

%description
KissFFT is a mixed-radix Fast Fourier Transform library. This package
builds the float variant, libkissfft-float.so.131, which is what KDE
Dragon Media Backend links.

# The 131.2.0 git tag still reports 131.1.0 from the Makefile.
%prep -a
sed -i 's/^export KFVER_MINOR = 1$/export KFVER_MINOR = 2/' Makefile

%files
%doc README.md COPYING
%{_libdir}/libkissfft-float.so.131*

%package	devel
Summary:	Development files for kissfft
Group:		Development/C
Requires:	%{name} = %{EVRD}

%description	devel
Headers, cmake config and the kissfft-float pkg-config file.

%files	devel
%{_includedir}/kissfft/
%{_libdir}/libkissfft-float.so
%{_libdir}/pkgconfig/kissfft-float.pc
%{_libdir}/cmake/kissfft/

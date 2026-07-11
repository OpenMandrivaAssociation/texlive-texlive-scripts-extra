%global tl_name texlive-scripts-extra
%global tl_revision 78162

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	TeX Live scripts
Group:		Publishing
URL:		https://www.ctan.org/pkg/texlive-scripts-extra
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/texlive-scripts-extra.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/texlive-scripts-extra.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(texlive-scripts-extra.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Miscellaneous scripts maintained as part of TeX Live, but not important
for the infrastructure. Thus, this is not part of scheme-infraonly or
tlcritical, just a normal package.


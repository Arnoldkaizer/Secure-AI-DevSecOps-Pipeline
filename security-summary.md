# Security Assessment Summary

## Overall Risk: HIGH

## Summary

- Total findings: 235
- Scanner errors: 0

## Severity Breakdown

| Severity | Count |
|---|---:|
| Critical | 0 |
| High | 54 |
| Medium | 81 |
| Low | 88 |
| Unknown | 12 |

## Findings

| Tool | Rule | Severity | Resource | Package | Installed Version | Fixed Version | Line | Description |
|---|---|---|---|---|---|---|---:|---|
| Trivy | CVE-2011-3374 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | apt | 3.0.4 |  |  | It was found that apt-key in apt, all versions, do not correctly valid ... |
| Trivy | TEMP-0841856-B18BAF | LOW | secure-devsecops-pipeline:ci (debian 13.8) | bash | 5.2.37-2+b10 |  |  | [Privilege escalation possible to other user than root] |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | bsdutils | 1:2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | bsdutils | 1:2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | bsdutils | 1:2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | bsdutils | 1:2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | bsdutils | 1:2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | bsdutils | 1:2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2017-18018 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | coreutils | 9.7-3 |  |  | coreutils: race condition vulnerability in chown and chgrp |
| Trivy | CVE-2025-5278 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | coreutils | 9.7-3 |  |  | coreutils: Heap Buffer Under-Read in GNU Coreutils sort via Key Specification |
| Trivy | CVE-2026-56391 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | coreutils | 9.7-3 |  |  | coreutils: GNU coreutils uniq: Denial of Service and information disclosure via out-of-bounds read with multibyte input |
| Trivy | CVE-2026-56392 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | coreutils | 9.7-3 |  |  | coreutils: GNU coreutils unexpand: Denial of Service via crafted tab stop values |
| Trivy | CVE-2026-102473 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | dash | 0.5.12-12 |  |  | dash: dash: Super-polynomial backtracking in pmatch when libc fnmatch is disabled |
| Trivy | CVE-2026-102474 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | dash | 0.5.12-12 |  |  | dash: dash: Heap out-of-bounds write in conv_escape via undersized Unicode escape reservation |
| Trivy | CVE-2026-53910 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | diffutils | 1:3.10-4 |  |  | diffutils: heap‑based buffer overflow due to multiple signed integer overflows in line‑mapping calculations |
| Trivy | CVE-2026-91094 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | dpkg | 1.22.22 |  |  | A directory traversal bug was discovered when unpacking 3.0 (quilt) so ... |
| Trivy | CVE-2026-102010 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | gcc-14-base | 14.2.0-19 |  |  | gcc-toolset-15-gcc: gcc: gcc-toolset-16: gcc: Denial of Service via use-after-free in binary heap erase_if |
| Trivy | CVE-2026-114690 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | gcc-14-base | 14.2.0-19 |  |  | gcc: Confirmed out-of-bounds read/write in libstdc++ parallel `std |
| Trivy | CVE-2026-114691 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | gcc-14-base | 14.2.0-19 |  |  | gcc: Integer wrap in `std |
| Trivy | CVE-2026-115455 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | gcc-14-base | 14.2.0-19 |  |  | gcc: Stack overflow in std::bitset on libstdc++ |
| Trivy | CVE-2026-125709 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | gcc-14-base | 14.2.0-19 |  |  | libstdc++: overflow leaves streambuf in inconsistent state on I/O error. |
| Trivy | CVE-2026-95619 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | gcc-14-base | 14.2.0-19 |  |  | gcc: libstdc++ integer overflow in `new` operator |
| Trivy | CVE-2026-115456 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | gcc-14-base | 14.2.0-19 |  |  | gcc: Out-of-bounds read in std::from_chars |
| Trivy | CVE-2026-54369 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libacl1 | 2.3.2-2+b1 |  |  | acl: Symlink traversal privilege escalation via libacl functions |
| Trivy | CVE-2026-54370 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libacl1 | 2.3.2-2+b1 |  |  | acl: TOCTOU Symlink Traversal via getfacl/setfacl |
| Trivy | CVE-2011-3374 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libapt-pkg7.0 | 3.0.4 |  |  | It was found that apt-key in apt, all versions, do not correctly valid ... |
| Trivy | CVE-2026-54371 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libattr1 | 1:2.5.2-3 |  |  | attr: attr: Symlink Traversal Privilege Escalation via getfattr and setfattr |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libblkid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libblkid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libblkid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libblkid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libblkid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libblkid1 | 2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2026-42250 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libbz2-1.0 | 1.0.8-6 |  |  | bzip2: bzip2: Denial of Service in bzip2recover via a specially crafted file |
| Trivy | CVE-2026-115819 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: glibc: Memory corruption via out-of-bounds write in wide scanf functions |
| Trivy | CVE-2026-121757 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via out-of-bounds read in CP949 character conversion |
| Trivy | CVE-2026-121758 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via out-of-bounds read in ISO-2022-CN-EXT decoder |
| Trivy | CVE-2026-124024 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | Converting crafted input from UCS-4 to IBM1390 or IBM1399 character en ... |
| Trivy | CVE-2026-84243 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: glibc: Arbitrary code execution via directory traversal in LANGUAGE environment variable |
| Trivy | CVE-2010-4756 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: glob implementation can cause excessive CPU and memory consumption due to crafted glob expressions |
| Trivy | CVE-2018-20796 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: uncontrolled recursion in function check_dst_limits_calc_pos_1 in posix/regexec.c |
| Trivy | CVE-2019-1010022 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: stack guard protection bypass |
| Trivy | CVE-2019-1010023 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: running ldd on malicious ELF leads to code execution because of wrong size computation |
| Trivy | CVE-2019-1010024 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: ASLR bypass using cache of thread stack and heap |
| Trivy | CVE-2019-1010025 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: information disclosure of heap addresses of pthread_created thread |
| Trivy | CVE-2019-9192 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: uncontrolled recursion in function check_dst_limits_calc_pos_1 in posix/regexec.c |
| Trivy | CVE-2026-100290 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via memory allocation failure during regular expression processing |
| Trivy | CVE-2026-126765 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc-bin | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via double free in glob functions |
| Trivy | CVE-2026-115819 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: glibc: Memory corruption via out-of-bounds write in wide scanf functions |
| Trivy | CVE-2026-121757 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via out-of-bounds read in CP949 character conversion |
| Trivy | CVE-2026-121758 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via out-of-bounds read in ISO-2022-CN-EXT decoder |
| Trivy | CVE-2026-124024 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | Converting crafted input from UCS-4 to IBM1390 or IBM1399 character en ... |
| Trivy | CVE-2026-84243 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: glibc: Arbitrary code execution via directory traversal in LANGUAGE environment variable |
| Trivy | CVE-2010-4756 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: glob implementation can cause excessive CPU and memory consumption due to crafted glob expressions |
| Trivy | CVE-2018-20796 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: uncontrolled recursion in function check_dst_limits_calc_pos_1 in posix/regexec.c |
| Trivy | CVE-2019-1010022 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: stack guard protection bypass |
| Trivy | CVE-2019-1010023 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: running ldd on malicious ELF leads to code execution because of wrong size computation |
| Trivy | CVE-2019-1010024 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: ASLR bypass using cache of thread stack and heap |
| Trivy | CVE-2019-1010025 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: information disclosure of heap addresses of pthread_created thread |
| Trivy | CVE-2019-9192 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: uncontrolled recursion in function check_dst_limits_calc_pos_1 in posix/regexec.c |
| Trivy | CVE-2026-100290 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via memory allocation failure during regular expression processing |
| Trivy | CVE-2026-126765 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libc6 | 2.41-12+deb13u5 |  |  | glibc: glibc: Denial of Service via double free in glob functions |
| Trivy | CVE-2026-102010 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libgcc-s1 | 14.2.0-19 |  |  | gcc-toolset-15-gcc: gcc: gcc-toolset-16: gcc: Denial of Service via use-after-free in binary heap erase_if |
| Trivy | CVE-2026-114690 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libgcc-s1 | 14.2.0-19 |  |  | gcc: Confirmed out-of-bounds read/write in libstdc++ parallel `std |
| Trivy | CVE-2026-114691 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libgcc-s1 | 14.2.0-19 |  |  | gcc: Integer wrap in `std |
| Trivy | CVE-2026-115455 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libgcc-s1 | 14.2.0-19 |  |  | gcc: Stack overflow in std::bitset on libstdc++ |
| Trivy | CVE-2026-125709 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libgcc-s1 | 14.2.0-19 |  |  | libstdc++: overflow leaves streambuf in inconsistent state on I/O error. |
| Trivy | CVE-2026-95619 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libgcc-s1 | 14.2.0-19 |  |  | gcc: libstdc++ integer overflow in `new` operator |
| Trivy | CVE-2026-115456 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libgcc-s1 | 14.2.0-19 |  |  | gcc: Out-of-bounds read in std::from_chars |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | liblastlog2-2 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | liblastlog2-2 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | liblastlog2-2 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | liblastlog2-2 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | liblastlog2-2 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | liblastlog2-2 | 2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | TEMP-0000000-071C74 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | liblzma5 | 5.8.1-1+deb13u2 |  |  | [GHSA-vhhh-g38j-pr8q: LZMA2 encoder data corruption] |
| Trivy | TEMP-0000000-6EAC3E | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | liblzma5 | 5.8.1-1+deb13u2 |  |  | [GHSA-6237-3fq8-r2hg: x86 filter deadlock and data corruption] |
| Trivy | TEMP-0000000-BA0480 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | liblzma5 | 5.8.1-1+deb13u2 |  |  | [GHSA-jvh7-x64f-69mg: Threaded encoder reinitialization bugs] |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libmount1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libmount1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libmount1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libmount1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libmount1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libmount1 | 2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2025-69720 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libncursesw6 | 6.5+20250216-2 |  |  | ncurses: ncurses: Buffer overflow vulnerability may lead to arbitrary code execution. |
| Trivy | CVE-2025-6141 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libncursesw6 | 6.5+20250216-2 |  |  | gnu-ncurses: ncurses Stack Buffer Overflow |
| Trivy | CVE-2026-54411 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libpam-modules | 1.7.0-5 |  |  | linux-pam: Plaintext password recovery via timing discrepancy in pam_userdb module |
| Trivy | CVE-2026-137898 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libpam-modules | 1.7.0-5 |  |  | pam: Linux-PAM pam_econf local privilege escalation via relative "(null)" config directory from empty vendor directory handling |
| Trivy | CVE-2026-54411 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libpam-modules-bin | 1.7.0-5 |  |  | linux-pam: Plaintext password recovery via timing discrepancy in pam_userdb module |
| Trivy | CVE-2026-137898 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libpam-modules-bin | 1.7.0-5 |  |  | pam: Linux-PAM pam_econf local privilege escalation via relative "(null)" config directory from empty vendor directory handling |
| Trivy | CVE-2026-54411 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libpam-runtime | 1.7.0-5 |  |  | linux-pam: Plaintext password recovery via timing discrepancy in pam_userdb module |
| Trivy | CVE-2026-137898 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libpam-runtime | 1.7.0-5 |  |  | pam: Linux-PAM pam_econf local privilege escalation via relative "(null)" config directory from empty vendor directory handling |
| Trivy | CVE-2026-54411 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libpam0g | 1.7.0-5 |  |  | linux-pam: Plaintext password recovery via timing discrepancy in pam_userdb module |
| Trivy | CVE-2026-137898 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libpam0g | 1.7.0-5 |  |  | pam: Linux-PAM pam_econf local privilege escalation via relative "(null)" config directory from empty vendor directory handling |
| Trivy | TEMP-0000000-402D17 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | libseccomp2 | 2.6.0-2 |  |  | [GHSA-4q85-33p6-j5g6: Incorrect 64-bit comparison merge in libseccomp can weaken seccomp filters] |
| Trivy | TEMP-0000000-414660 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | libseccomp2 | 2.6.0-2 |  |  | [GHSA-35x7-vh54-jvqf: Incorrect accumulator reloads when comparing arguments can lead to erroneous actions] |
| Trivy | TEMP-0000000-43231F | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | libseccomp2 | 2.6.0-2 |  |  | [GHSA-2hqh-5c36-grrm: Oversized seccomp filters can trigger libseccomp heap corruption] |
| Trivy | TEMP-0000000-AE2C66 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | libseccomp2 | 2.6.0-2 |  |  | [GHSA-84vx-jqqr-h4f2: Unmatched seccomp transaction rejections can result in a segmentation fault] |
| Trivy | TEMP-0000000-ED49F3 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | libseccomp2 | 2.6.0-2 |  |  | [GHSA-q75f-27j4-2h7j: Missing syscall-number load in BPF filter can bypass seccomp restrictions] |
| Trivy | TEMP-0000000-F88C7E | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | libseccomp2 | 2.6.0-2 |  |  | [GHSA-qxh5-4cq9-6mjx: Crafted seccomp rules can trigger an infinite loop in libseccomp] |
| Trivy | TEMP-0000000-FCA4C0 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | libseccomp2 | 2.6.0-2 |  |  | [GHSA-46fr-jh49-xvhx: Oversized seccomp filters can trigger libseccomp double free] |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsmartcols1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsmartcols1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsmartcols1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsmartcols1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsmartcols1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsmartcols1 | 2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2026-119373 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Denial of service via heap-based buffer overflow in FTS5 |
| Trivy | CVE-2026-119374 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Arbitrary code execution via corrupted FTS5 index |
| Trivy | CVE-2026-119379 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Arbitrary code execution via crafted session changesets |
| Trivy | CVE-2026-119371 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Denial of Service via stack exhaustion from deeply nested Common Table Expressions |
| Trivy | CVE-2026-119372 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Denial of Service via use-after-free in full-text search |
| Trivy | CVE-2026-119375 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Information disclosure via undersized WAL page size |
| Trivy | CVE-2026-119376 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Denial of Service via stack exhaustion from chained COLLATE operators |
| Trivy | CVE-2026-119378 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Denial of Service via use-after-free in R-Tree extension |
| Trivy | CVE-2026-119591 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Denial of Service via stack exhaustion in countOfViewOptimization() |
| Trivy | CVE-2026-50812 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: SQLite: Denial of Service via malformed changeset in Session Extension |
| Trivy | CVE-2026-50813 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: SQLite: Information disclosure via Session Extension changeset merge path |
| Trivy | CVE-2021-45346 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: crafted SQL query allows a malicious user to obtain sensitive information |
| Trivy | CVE-2025-70873 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: SQLite: Information Disclosure via Crafted ZIP File |
| Trivy | CVE-2026-119377 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsqlite3-0 | 3.46.1-7+deb13u2 |  |  | sqlite: sqlite: Authorization bypass via USING clause in JOIN queries |
| Trivy | CVE-2026-107494 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via unbounded QUIC frame queueing |
| Trivy | CVE-2026-124709 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via memory leak in QUIC stream handling |
| Trivy | CVE-2026-107496 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via crafted EC certificate in CMS encryption |
| Trivy | CVE-2026-121482 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via crafted CMS or PKCS#7 SignedData message |
| Trivy | CVE-2026-35190 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via out-of-bounds read during TLS key-share processing |
| Trivy | CVE-2026-84786 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via NULL pointer dereference during DANE TLSA record processing |
| Trivy | CVE-2026-95690 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 |  |  | openssl: openssl: Denial of service via crafted out-of-sequence DTLS handshake fragments |
| Trivy | CVE-2026-95691 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via overlapping QUIC CRYPTO frame processing |
| Trivy | CVE-2026-95692 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via out-of-bounds read in AES-GCM-SIV |
| Trivy | CVE-2026-107493 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via malformed PEM data in PEM_X509_INFO_read_bio_ex |
| Trivy | CVE-2026-120666 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Message forgery via improper processing of additional authenticated data in AES-SIV |
| Trivy | CVE-2026-121481 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 |  |  | openssl: openssl: Out-of-bounds write via integer overflow in EVP_EncodeBlock() |
| Trivy | CVE-2026-84785 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via unbounded out-of-order QUIC stream fragment buffering |
| Trivy | CVE-2026-88822 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Information disclosure via uninitialized memory in QUIC peer detection |
| Trivy | CVE-2026-88823 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Message authentication bypass via zero-length AAD update |
| Trivy | CVE-2026-102010 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libstdc++6 | 14.2.0-19 |  |  | gcc-toolset-15-gcc: gcc: gcc-toolset-16: gcc: Denial of Service via use-after-free in binary heap erase_if |
| Trivy | CVE-2026-114690 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libstdc++6 | 14.2.0-19 |  |  | gcc: Confirmed out-of-bounds read/write in libstdc++ parallel `std |
| Trivy | CVE-2026-114691 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libstdc++6 | 14.2.0-19 |  |  | gcc: Integer wrap in `std |
| Trivy | CVE-2026-115455 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libstdc++6 | 14.2.0-19 |  |  | gcc: Stack overflow in std::bitset on libstdc++ |
| Trivy | CVE-2026-125709 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libstdc++6 | 14.2.0-19 |  |  | libstdc++: overflow leaves streambuf in inconsistent state on I/O error. |
| Trivy | CVE-2026-95619 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libstdc++6 | 14.2.0-19 |  |  | gcc: libstdc++ integer overflow in `new` operator |
| Trivy | CVE-2026-115456 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libstdc++6 | 14.2.0-19 |  |  | gcc: Out-of-bounds read in std::from_chars |
| Trivy | CVE-2026-16742 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libsystemd0 | 257.13-1~deb13u1 |  |  | systemd: systemd-homed: Local privilege escalation via missing home-record signature verification |
| Trivy | CVE-2026-15059 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libsystemd0 | 257.13-1~deb13u1 |  |  | systemd: systemd-oomd: Unprivileged users can terminate arbitrary processes via IPC API |
| Trivy | CVE-2013-4392 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsystemd0 | 257.13-1~deb13u1 |  |  | systemd: TOCTOU race condition when updating file permissions and SELinux security contexts |
| Trivy | CVE-2023-31437 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsystemd0 | 257.13-1~deb13u1 |  |  | An issue was discovered in systemd 253. An attacker can modify a seale ... |
| Trivy | CVE-2023-31438 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsystemd0 | 257.13-1~deb13u1 |  |  | An issue was discovered in systemd 253. An attacker can truncate a sea ... |
| Trivy | CVE-2023-31439 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libsystemd0 | 257.13-1~deb13u1 |  |  | An issue was discovered in systemd 253. An attacker can modify the con ... |
| Trivy | CVE-2025-69720 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libtinfo6 | 6.5+20250216-2 |  |  | ncurses: ncurses: Buffer overflow vulnerability may lead to arbitrary code execution. |
| Trivy | CVE-2025-6141 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libtinfo6 | 6.5+20250216-2 |  |  | gnu-ncurses: ncurses Stack Buffer Overflow |
| Trivy | CVE-2026-16742 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libudev1 | 257.13-1~deb13u1 |  |  | systemd: systemd-homed: Local privilege escalation via missing home-record signature verification |
| Trivy | CVE-2026-15059 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libudev1 | 257.13-1~deb13u1 |  |  | systemd: systemd-oomd: Unprivileged users can terminate arbitrary processes via IPC API |
| Trivy | CVE-2013-4392 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libudev1 | 257.13-1~deb13u1 |  |  | systemd: TOCTOU race condition when updating file permissions and SELinux security contexts |
| Trivy | CVE-2023-31437 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libudev1 | 257.13-1~deb13u1 |  |  | An issue was discovered in systemd 253. An attacker can modify a seale ... |
| Trivy | CVE-2023-31438 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libudev1 | 257.13-1~deb13u1 |  |  | An issue was discovered in systemd 253. An attacker can truncate a sea ... |
| Trivy | CVE-2023-31439 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libudev1 | 257.13-1~deb13u1 |  |  | An issue was discovered in systemd 253. An attacker can modify the con ... |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libuuid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libuuid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libuuid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | libuuid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | libuuid1 | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | libuuid1 | 2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | login | 1:4.16.0-2+really2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | login | 1:4.16.0-2+really2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | login | 1:4.16.0-2+really2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | login | 1:4.16.0-2+really2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | login | 1:4.16.0-2+really2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | login | 1:4.16.0-2+really2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2007-5686 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | login.defs | 1:4.17.4-2+deb13u1 |  |  | initscripts in rPath Linux 1 sets insecure permissions for the /var/lo ... |
| Trivy | CVE-2024-56433 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | login.defs | 1:4.17.4-2+deb13u1 |  |  | shadow-utils: Default subordinate ID configuration in /etc/login.defs could lead to compromise |
| Trivy | TEMP-0628843-DBAD28 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | login.defs | 1:4.17.4-2+deb13u1 |  |  | [more related to CVE-2005-4890] |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | mount | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | mount | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | mount | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | mount | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | mount | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | mount | 2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2025-69720 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | ncurses-base | 6.5+20250216-2 |  |  | ncurses: ncurses: Buffer overflow vulnerability may lead to arbitrary code execution. |
| Trivy | CVE-2025-6141 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | ncurses-base | 6.5+20250216-2 |  |  | gnu-ncurses: ncurses Stack Buffer Overflow |
| Trivy | CVE-2025-69720 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | ncurses-bin | 6.5+20250216-2 |  |  | ncurses: ncurses: Buffer overflow vulnerability may lead to arbitrary code execution. |
| Trivy | CVE-2025-6141 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | ncurses-bin | 6.5+20250216-2 |  |  | gnu-ncurses: ncurses Stack Buffer Overflow |
| Trivy | CVE-2026-107494 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via unbounded QUIC frame queueing |
| Trivy | CVE-2026-124709 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via memory leak in QUIC stream handling |
| Trivy | CVE-2026-107496 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via crafted EC certificate in CMS encryption |
| Trivy | CVE-2026-121482 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via crafted CMS or PKCS#7 SignedData message |
| Trivy | CVE-2026-35190 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via out-of-bounds read during TLS key-share processing |
| Trivy | CVE-2026-84786 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via NULL pointer dereference during DANE TLSA record processing |
| Trivy | CVE-2026-95690 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 |  |  | openssl: openssl: Denial of service via crafted out-of-sequence DTLS handshake fragments |
| Trivy | CVE-2026-95691 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via overlapping QUIC CRYPTO frame processing |
| Trivy | CVE-2026-95692 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via out-of-bounds read in AES-GCM-SIV |
| Trivy | CVE-2026-107493 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via malformed PEM data in PEM_X509_INFO_read_bio_ex |
| Trivy | CVE-2026-120666 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Message forgery via improper processing of additional authenticated data in AES-SIV |
| Trivy | CVE-2026-121481 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 |  |  | openssl: openssl: Out-of-bounds write via integer overflow in EVP_EncodeBlock() |
| Trivy | CVE-2026-84785 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via unbounded out-of-order QUIC stream fragment buffering |
| Trivy | CVE-2026-88822 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Information disclosure via uninitialized memory in QUIC peer detection |
| Trivy | CVE-2026-88823 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Message authentication bypass via zero-length AAD update |
| Trivy | CVE-2026-107494 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via unbounded QUIC frame queueing |
| Trivy | CVE-2026-124709 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via memory leak in QUIC stream handling |
| Trivy | CVE-2026-107496 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via crafted EC certificate in CMS encryption |
| Trivy | CVE-2026-121482 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via crafted CMS or PKCS#7 SignedData message |
| Trivy | CVE-2026-35190 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via out-of-bounds read during TLS key-share processing |
| Trivy | CVE-2026-84786 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via NULL pointer dereference during DANE TLSA record processing |
| Trivy | CVE-2026-95690 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 |  |  | openssl: openssl: Denial of service via crafted out-of-sequence DTLS handshake fragments |
| Trivy | CVE-2026-95691 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via overlapping QUIC CRYPTO frame processing |
| Trivy | CVE-2026-95692 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via out-of-bounds read in AES-GCM-SIV |
| Trivy | CVE-2026-107493 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Denial of Service via malformed PEM data in PEM_X509_INFO_read_bio_ex |
| Trivy | CVE-2026-120666 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Message forgery via improper processing of additional authenticated data in AES-SIV |
| Trivy | CVE-2026-121481 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 |  |  | openssl: openssl: Out-of-bounds write via integer overflow in EVP_EncodeBlock() |
| Trivy | CVE-2026-84785 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Denial of Service via unbounded out-of-order QUIC stream fragment buffering |
| Trivy | CVE-2026-88822 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: openssl: Information disclosure via uninitialized memory in QUIC peer detection |
| Trivy | CVE-2026-88823 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |  | openssl: OpenSSL: Message authentication bypass via zero-length AAD update |
| Trivy | CVE-2007-5686 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | passwd | 1:4.17.4-2+deb13u1 |  |  | initscripts in rPath Linux 1 sets insecure permissions for the /var/lo ... |
| Trivy | CVE-2024-56433 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | passwd | 1:4.17.4-2+deb13u1 |  |  | shadow-utils: Default subordinate ID configuration in /etc/login.defs could lead to compromise |
| Trivy | TEMP-0628843-DBAD28 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | passwd | 1:4.17.4-2+deb13u1 |  |  | [more related to CVE-2005-4890] |
| Trivy | CVE-2026-9538 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | perl-base | 5.40.1-6+deb13u1 |  |  | perl-Archive-Tar: perl-Archive-Tar: Denial of Service via crafted tar header with large entry size |
| Trivy | CVE-2026-15534 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | perl-base | 5.40.1-6+deb13u1 |  |  | perl: Perl: Arbitrary code execution via out-of-bounds memory access in regular expression engine. |
| Trivy | CVE-2026-82560 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | perl-base | 5.40.1-6+deb13u1 |  |  | Pod::Text versions before 6.1.1 for Perl allow CPU and memory exhausti ... |
| Trivy | CVE-2011-4116 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | perl-base | 5.40.1-6+deb13u1 |  |  | perl: File:: Temp insecure temporary file handling |
| Trivy | CVE-2026-40558 | UNKNOWN | secure-devsecops-pipeline:ci (debian 13.8) | perl-base | 5.40.1-6+deb13u1 |  |  | Net::FTP versions before 3.17 for Perl connect the passive data channe ... |
| Trivy | TEMP-0517018-A83CE6 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | sysvinit-utils | 3.14-4 |  |  | [sysvinit: no-root option in expert installer exposes locally exploitable security flaw] |
| Trivy | CVE-2026-18477 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | tar | 1.35+dfsg-3.1 |  |  | tar: tar: TOCTOU in incremental dumpdir 'X' rename handling allows restore path escape |
| Trivy | CVE-2026-18508 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | tar | 1.35+dfsg-3.1 |  |  | tar: tar: --one-top-level hardlink targets not confined to top-level directory enabling arbitrary file overwrite |
| Trivy | CVE-2026-5704 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | tar | 1.35+dfsg-3.1 |  |  | tar: tar: Hidden file injection via crafted archives |
| Trivy | CVE-2005-2541 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | tar | 1.35+dfsg-3.1 |  |  | tar: does not properly warn the user when extracting setuid or setgid files |
| Trivy | TEMP-0290435-0B57B5 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | tar | 1.35+dfsg-3.1 |  |  | [tar's rmt command may have undesired side effects] |
| Trivy | CVE-2026-76642 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | util-linux | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: failed external mount helper still runs privileged X-mount post-hooks |
| Trivy | CVE-2026-78408 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | util-linux | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: nsenter --join-cgroup leaks root cgroup migration authority |
| Trivy | CVE-2026-78409 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | util-linux | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: X-mount.subdir detached-tree resolution can escape via intermediate symlinks |
| Trivy | CVE-2026-78410 | HIGH | secure-devsecops-pipeline:ci (debian 13.8) | util-linux | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: restricted bind mounts do not pin the source, allowing X-mount.owner/group/mode redirection |
| Trivy | CVE-2026-3184 | MEDIUM | secure-devsecops-pipeline:ci (debian 13.8) | util-linux | 2.41.5-0+deb13u1 |  |  | util-linux: util-linux: Access control bypass due to improper hostname canonicalization |
| Trivy | CVE-2022-0563 | LOW | secure-devsecops-pipeline:ci (debian 13.8) | util-linux | 2.41.5-0+deb13u1 |  |  | util-linux: partial disclosure of arbitrary files in chfn and chsh when compiled with libreadline |
| Trivy | CVE-2025-47273 | HIGH | Python | setuptools | 70.3.0 | 78.1.1 |  | setuptools: Path Traversal Vulnerability in setuptools PackageIndex |
| Trivy | CVE-2026-59890 | MEDIUM | Python | setuptools | 70.3.0 | 83.0.0 |  | setuptools: setuptools: MANIFEST.in exclusion bypass in sdist via Unicode normalization collision (NFC/NFD) |
| Trivy | GHSA-xmj3-9gf7-h52w | LOW | Python | setuptools | 70.3.0 | 84.1.0 |  | setuptools: Windows path escape via namespace_packages.txt during legacy wheel installation  Description |

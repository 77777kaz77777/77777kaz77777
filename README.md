# Linux Systems Administration & Infrastructure Automation

I build and run Linux servers, automate them with Ansible, Bash and GitHub Actions, and document what I run so it can be rebuilt. I daily-drive Fedora COSMIC to stay hands-on with the Linux ecosystem.

**Currently working with:** Podman Quadlets, Caddy reverse proxy, container management.

---

### Core Focus Areas

- **Infrastructure & CI/CD Automation:** Deploying servers and testing cross-distro scripts using Ansible, Python, Bash, and GitHub Actions.
- **System Security & Hardening:** Locking down operating systems with SELinux, AppArmor, firewalld, and LUKS2/TPM2 encryption, with scheduled ClamAV scans run by systemd timers.
- **Storage & Backups:** Managing BTRFS file systems, automated snapshot lifecycles (`snapper`/`btrbk`), encrypted restic backups managed with Backrest, and bare-metal disaster recovery plans.
- **Containers & Virtualization:** Running self-hosted services on a headless Rocky Linux 10 server as rootless Podman Quadlets managed by systemd and administered through Cockpit, with extensive hands-on experience building virtualized environments in Proxmox VE, KVM/QEMU, Docker, and LXC.
- **Networking & Monitoring:** Setting up encrypted mesh VPNs with Tailscale and WireGuard, internal DNS with CoreDNS, HTTPS reverse proxying with Caddy, OpenWrt routers with AdGuard Home, and health checks with ntfy push alerts.

---

### Featured Repositories

#### 1. [linux-environment-automation](https://77777kaz77777.github.io/linux-environment-automation/)
[![Live Docs](https://img.shields.io/badge/Docs-GitHub_Pages-0078D6?style=for-the-badge&logo=githubpages&logoColor=white)](https://77777kaz77777.github.io/linux-environment-automation/)
[![Source Code](https://img.shields.io/badge/Code-GitHub_Repo-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/77777kaz77777/linux-environment-automation)

*Cross-distro workstation automation, security hardening, and environment setup.*
- **System Maintenance:** Automated patching and setup routines for Fedora, Arch Linux, CachyOS, Rocky Linux, Ubuntu, and Linux Mint.
- **Security & Hardening:** Per-distro hardening scripts (Fedora, CachyOS, Mint), scheduled ClamAV scans via systemd timers, `sysctl` kernel/network tweaks, and multi-distro execution tests in GitHub Actions.
- **Workspace Provisioning:** Version-controlled dotfiles, custom Bash aliases, and terminal configs for fast, consistent deployment.

#### 2. [sysadmin-automation-scripts](https://github.com/77777kaz77777/sysadmin-automation-scripts)
[![Source Code](https://img.shields.io/badge/Code-GitHub_Repo-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/77777kaz77777/sysadmin-automation-scripts)

*Practical scripts and playbooks for server setup, container management, and access control.*
- **Proxmox Orchestration:** Ansible playbooks for spinning up and tearing down virtual machines and LXC containers from templates.
- **Identity & Access Control:** Python and Bash utilities to automate user permissions and role assignments cleanly.
- **Account Bootstrapping:** Zero-touch scripts for local user account creation across Linux and Windows systems.
- **Cluster & Network Setup:** Scripts for joining a secondary Proxmox node and configuring a Linux router.

#### 3. [documentation-and-cheat-sheets](https://77777kaz77777.github.io/documentation-and-cheat-sheets/)
[![Live Docs](https://img.shields.io/badge/Docs-GitHub_Pages-0078D6?style=for-the-badge&logo=githubpages&logoColor=white)](https://77777kaz77777.github.io/documentation-and-cheat-sheets/)
[![Source Code](https://img.shields.io/badge/Code-GitHub_Repo-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/77777kaz77777/documentation-and-cheat-sheets)

*Step-by-step technical guides, operational runbooks, and recovery checklists.*
- **Disaster Recovery:** Practical guides on BTRFS snapshot recovery, bootloader repair, and bare-metal restores.
- **Container & VM Operations:** Runbooks for running isolated workloads via KVM/QEMU, rootless Podman and Quadlets, Docker, LXC, and Proxmox.
- **Homelab Services:** Cheat sheets for Caddy, CoreDNS, AdGuard Home, ntfy, and restic/Backrest backups.
- **Networking & Security:** Reference guides for deploying mesh VPNs (Tailscale, WireGuard), DNS sinkholing, firewall rules, SSH hardening, and TPM2/LUKS auto-unlock.
- **Cross-Platform:** Command references for macOS, Windows (PowerShell, Sysinternals, winget), and every major Linux package manager.

---

### Homelab

A headless Rocky Linux 10 server that runs my everyday services, set up from scripts in Git so it can be rebuilt.

- **Services:** Nextcloud with Collabora Online, Paperless-ngx, Miniflux, Ollama with Open WebUI and a Homepage dashboard, each running as a rootless Podman Quadlet managed by systemd.
- **Access:** reachable only over Tailscale, with no ports open to the internet. Caddy serves HTTPS on internal names that CoreDNS resolves.
- **Network:** an OpenWrt router with AdGuard Home for DNS filtering.
- **Backups and recovery:** encrypted restic backups managed with Backrest, BTRFS snapshots and written restore steps.
- **Monitoring:** Cockpit for administration, and health checks that send alerts through ntfy.

---

### Technology Stack

**Virtualization & Containers**<br>
![Proxmox](https://img.shields.io/badge/Proxmox-E57000?style=for-the-badge&logo=proxmox&logoColor=white)
![Podman](https://img.shields.io/badge/Podman-892CA0?style=for-the-badge&logo=podman&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![KVM](https://img.shields.io/badge/KVM-E95420?style=for-the-badge&logo=linux&logoColor=white)
![LXC](https://img.shields.io/badge/LXC-DD4814?style=for-the-badge&logo=linuxcontainers&logoColor=white)

**Automation & Scripting**<br>
![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=for-the-badge&logo=ansible&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

**Operating Systems**<br>
![Rocky Linux](https://img.shields.io/badge/Rocky_Linux-10B981?style=for-the-badge&logo=rockylinux&logoColor=white)
![Red Hat](https://img.shields.io/badge/Red_Hat-EE0000?style=for-the-badge&logo=redhat&logoColor=white)
![Fedora](https://img.shields.io/badge/Fedora-51A2DA?style=for-the-badge&logo=fedora&logoColor=white)
![Arch Linux](https://img.shields.io/badge/Arch_Linux-1793D1?style=for-the-badge&logo=archlinux&logoColor=white)
![Debian](https://img.shields.io/badge/Debian-A81D33?style=for-the-badge&logo=debian&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge)

**Networking & Security**<br>
![Tailscale](https://img.shields.io/badge/Tailscale-242424?style=for-the-badge&logo=tailscale&logoColor=white)
![WireGuard](https://img.shields.io/badge/WireGuard-88171A?style=for-the-badge&logo=wireguard&logoColor=white)
![Caddy](https://img.shields.io/badge/Caddy-1F88C0?style=for-the-badge&logo=caddy&logoColor=white)
![firewalld](https://img.shields.io/badge/firewalld-EE0000?style=for-the-badge)
![SELinux](https://img.shields.io/badge/SELinux-CC0000?style=for-the-badge)
![restic](https://img.shields.io/badge/restic-1F6FEB?style=for-the-badge)

<details>
<summary><b>Other tools I use</b></summary>
<br>

**Virtualization & Containers**<br>
![Docker Compose](https://img.shields.io/badge/Docker_Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![QEMU](https://img.shields.io/badge/QEMU-FF6600?style=for-the-badge&logo=qemu&logoColor=white)
![VMware](https://img.shields.io/badge/VMware-607078?style=for-the-badge)
![Hyper-V](https://img.shields.io/badge/Hyper--V-0078D7?style=for-the-badge)

**Operating Systems**<br>
![CentOS](https://img.shields.io/badge/CentOS-262577?style=for-the-badge&logo=centos&logoColor=white)
![CachyOS](https://img.shields.io/badge/CachyOS-00AA88?style=for-the-badge)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Linux Mint](https://img.shields.io/badge/Linux_Mint-87CF3E?style=for-the-badge&logo=linuxmint&logoColor=white)
![COSMIC](https://img.shields.io/badge/COSMIC-6ACAD8?style=for-the-badge)
![macOS](https://img.shields.io/badge/macOS-000000?style=for-the-badge&logo=apple&logoColor=white)
![iOS](https://img.shields.io/badge/iOS-000000?style=for-the-badge&logo=apple&logoColor=white)
![Android](https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&logo=android&logoColor=white)

**Networking, Storage & Monitoring**<br>
![OpenWrt](https://img.shields.io/badge/OpenWrt-00B5E2?style=for-the-badge&logo=openwrt&logoColor=white)
![AdGuard Home](https://img.shields.io/badge/AdGuard_Home-68BC71?style=for-the-badge&logo=adguard&logoColor=white)
![CoreDNS](https://img.shields.io/badge/CoreDNS-0086FF?style=for-the-badge)
![BTRFS](https://img.shields.io/badge/BTRFS-005092?style=for-the-badge&logo=linux&logoColor=white)
![NFS](https://img.shields.io/badge/NFS-EA4335?style=for-the-badge&logo=linux&logoColor=white)
![Samba](https://img.shields.io/badge/Samba-C20000?style=for-the-badge&logo=samba&logoColor=white)

**Self-Hosted Services**<br>
![Nextcloud](https://img.shields.io/badge/Nextcloud-0082C9?style=for-the-badge&logo=nextcloud&logoColor=white)
![Collabora Online](https://img.shields.io/badge/Collabora_Online-5C2983?style=for-the-badge)
![Paperless-ngx](https://img.shields.io/badge/Paperless--ngx-17541F?style=for-the-badge)
![Miniflux](https://img.shields.io/badge/Miniflux-33445C?style=for-the-badge)
![linkding](https://img.shields.io/badge/linkding-5856E0?style=for-the-badge)
![Homepage](https://img.shields.io/badge/Homepage-0F172A?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Open WebUI](https://img.shields.io/badge/Open_WebUI-000000?style=for-the-badge)
![IT-Tools](https://img.shields.io/badge/IT--Tools-18A058?style=for-the-badge)
![Dozzle](https://img.shields.io/badge/Dozzle-1A2B3C?style=for-the-badge)
![ntfy](https://img.shields.io/badge/ntfy-317F6F?style=for-the-badge)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Cockpit](https://img.shields.io/badge/Cockpit-0066CC?style=for-the-badge)

**Security & Backups**<br>
![auditd](https://img.shields.io/badge/auditd-4A4A4A?style=for-the-badge)
![GnuPG](https://img.shields.io/badge/GnuPG-0093DD?style=for-the-badge&logo=gnuprivacyguard&logoColor=white)
![Backrest](https://img.shields.io/badge/Backrest-3B82F6?style=for-the-badge)

</details>

---

### GitHub Activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/77777kaz77777/77777kaz77777/output/stats-dark.svg" />
  <img src="https://raw.githubusercontent.com/77777kaz77777/77777kaz77777/output/stats-light.svg" alt="GitHub overview: contributions, commits, pull requests, issues, repositories and stars" width="420" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/77777kaz77777/77777kaz77777/output/languages-dark.svg" />
  <img src="https://raw.githubusercontent.com/77777kaz77777/77777kaz77777/output/languages-light.svg" alt="Most used languages across my public repositories" width="420" />
</picture>

</div>

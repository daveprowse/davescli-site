// Animated terminal shown next to the home page title.
// Put <div class="pt-terminal"></div> in a page and this fills it with a
// terminal (or a laptop with the terminal on its screen) that slowly types
// Linux commands. It pauses while the tab is hidden, and shows a finished
// session without typing if the visitor prefers reduced motion.
//
// STYLE picks the look: "laptop" or "terminal" (just the window).
(function () {
  const STYLE = "laptop";

  const PROMPT = "dave@linux-labs:~$ ";
  const MAX_LINES = 11;

  // Output text can be colored with {g}green{/}, {b}blue{/}, {m}magenta{/},
  // {o}orange{/} or {d}dim{/}. An output line written as { text, pause }
  // waits that many ms before it appears (handy for logs and "watch").

  // Always typed first, once.
  const FIRST = { cmd: "zensical serve", out: [
    "Serving /home/Projects/git/prowse-tech-zensical/site on http://localhost:8000",
    { text: "Build started", pause: 900 },
    { text: "No issues found", pause: 700 },
  ] };

  // Then these run in a random order, reshuffled every round.
  // To add a command, copy one block and change cmd and out.
  const POOL = [
    { cmd: "ip -br -c a && ip -c r", out: [
      "lo       {d}UNKNOWN{/}  {m}127.0.0.1/8{/} {b}::1/128{/}",
      "enp1s0   {g}UP{/}       {m}10.0.0.42/24{/}",
      "virbr0   {g}UP{/}       {m}192.168.122.1/24{/}",
      "default via {m}10.0.0.1{/} dev {b}enp1s0{/} proto dhcp",
      "{m}10.0.0.0/24{/} dev {b}enp1s0{/} proto kernel scope link",
      "{m}192.168.122.0/24{/} dev {b}virbr0{/} proto kernel scope link",
    ] },
    { cmd: "ss -tulnp", out: [
      "Netid State  Local Address:Port  Process",
      "udp   UNCONN 0.0.0.0:68          users:((\"dhclient\"))",
      "tcp   LISTEN 0.0.0.0:22          users:((\"sshd\"))",
      "tcp   LISTEN 127.0.0.1:9090      users:((\"prometheus\"))",
      "tcp   LISTEN 127.0.0.1:631       users:((\"cupsd\"))",
    ] },
    { cmd: "journalctl -f -o cat /usr/bin/gnome-shell", out: [
      { text: "{d}Window manager warning: Overwriting existing binding{/}", pause: 900 },
      { text: "{d}DING: Detected async api for thumbnails{/}", pause: 1400 },
      { text: "{d}Extension draw-on-gnome: enabled{/}", pause: 1600 },
      { text: "{d}GNOME Shell started at Tue Dec 01 2026 09:14:02{/}", pause: 1800 },
      { text: "^C", pause: 2000 },
    ] },
    { cmd: "ls -la", out: [
      "total 28",
      "drwxr-xr-x  5 dave dave 4096 Dec  1 09:12 {b}.{/}",
      "drwxr-xr-x 18 dave dave 4096 Nov 28 17:40 {b}..{/}",
      "drwxr-xr-x  8 dave dave 4096 Dec  1 09:10 {b}.git{/}",
      "-rw-r--r--  1 dave dave   13 Nov 30 14:02 .gitignore",
      "drwxr-xr-x  5 dave dave 4096 Dec  1 08:55 {b}docs{/}",
      "-rwxr-xr-x  1 dave dave  812 Nov 29 11:21 {g}deploy.sh{/}",
      "-rw-r--r--  1 dave dave 2188 Dec  1 08:31 zensical.toml",
    ] },
    { cmd: "watch ss -tun", out: [
      "Every 2.0s: ss -tun      linux-labs: Tue Dec  1 09:20:41 2026",
      " ",
      "Netid State  Local Address:Port  Peer Address:Port",
      "tcp   ESTAB  10.0.0.42:22        10.0.0.15:51544",
      "tcp   ESTAB  10.0.0.42:44218     140.82.112.3:443",
      "udp   ESTAB  10.0.0.42:53812     10.0.0.1:53",
      { text: "tcp   ESTAB  10.0.0.42:38870     10.0.0.20:9100", pause: 2200 },
      { text: "^C", pause: 2600 },
    ] },
    { cmd: "virsh list --all", out: [
      " Id   Name          State",
      " 1    debian-lab    {g}running{/}",
      " 2    rocky-lab     {g}running{/}",
      " -    ubuntu-test   {d}shut off{/}",
    ] },
    { cmd: "tofu plan -out lab.plan", out: [
      "Plan: {g}3 to add{/}, 0 to change, 0 to destroy.",
    ] },
    // ---- 20-linux-analysis-commands (Dave's Linux Labs) ----
    { cmd: "cat /etc/os-release", out: [
      "PRETTY_NAME=\"Debian GNU/Linux 13 (trixie)\"",
      "NAME=\"Debian GNU/Linux\"",
      "VERSION_ID=\"13\"",
      "VERSION=\"13 (trixie)\"",
      "VERSION_CODENAME=trixie",
      "ID=debian",
      "HOME_URL=\"https://www.debian.org/\"",
    ] },
    { cmd: "hostnamectl", out: [
      "     Static hostname: linux-labs",
      "           Icon name: computer-desktop",
      "             Chassis: desktop",
      "    Operating System: Debian GNU/Linux 13 (trixie)",
      "              Kernel: Linux 6.12.48-amd64",
      "        Architecture: x86-64",
    ] },
    { cmd: "uname -a", out: [
      "Linux linux-labs 6.12.48-amd64 #1 SMP PREEMPT_DYNAMIC Debian 6.12.48-1 x86_64 GNU/Linux",
    ] },
    { cmd: "uptime", out: [
      " 09:21:07 up 41 days,  6:12,  2 users,  load average: 0.18, 0.22, 0.19",
    ] },
    { cmd: "lscpu", out: [
      "Architecture:             x86_64",
      "CPU(s):                   16",
      "Model name:               AMD Ryzen 7 5800X 8-Core Processor",
      "Thread(s) per core:       2",
      "Core(s) per socket:       8",
      "Virtualization:           AMD-V",
      "L3 cache:                 32 MiB (1 instance)",
    ] },
    { cmd: "lshw -short", out: [
      "H/W path        Device     Class      Description",
      "==================================================",
      "/0/0                       memory     64KiB BIOS",
      "/0/1                       memory     32GiB System Memory",
      "/0/4                       processor  AMD Ryzen 7 5800X",
      "/0/100/1.1/0    /dev/nvme0 storage    Samsung SSD 980 1TB",
      "/0/100/2.2/0    enp1s0     network    RTL8125 2.5GbE Controller",
    ] },
    { cmd: "lspci -tv", out: [
      "-[0000:00]-+-00.0  Advanced Micro Devices, Inc. [AMD] Root Complex",
      "           +-01.1-[01]----00.0  Samsung NVMe SSD Controller 980",
      "           +-02.2-[02]----00.0  Realtek RTL8125 2.5GbE Controller",
      "           +-03.1-[03]--+-00.0  NVIDIA Corporation GA104 [RTX 3060 Ti]",
      "           |            \\-00.1  NVIDIA Corporation GA104 Audio",
      "           \\-14.0  AMD FCH SMBus Controller",
    ] },
    { cmd: "ss -tulnw", out: [
      "Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port",
      "icmp6 UNCONN 0      0                *:58                 *:*",
      "udp   UNCONN 0      0          0.0.0.0:68           0.0.0.0:*",
      "udp   UNCONN 0      0    192.168.122.1:53           0.0.0.0:*",
      "tcp   LISTEN 0      128        0.0.0.0:22           0.0.0.0:*",
      "tcp   LISTEN 0      4096     127.0.0.1:9090         0.0.0.0:*",
    ] },
    { cmd: "ping -c 3 1.1.1.1", out: [
      "PING 1.1.1.1 (1.1.1.1) 56(84) bytes of data.",
      { text: "64 bytes from 1.1.1.1: icmp_seq=1 ttl=57 time=11.8 ms", pause: 900 },
      { text: "64 bytes from 1.1.1.1: icmp_seq=2 ttl=57 time=12.1 ms", pause: 1000 },
      { text: "64 bytes from 1.1.1.1: icmp_seq=3 ttl=57 time=11.6 ms", pause: 1000 },
      { text: "--- 1.1.1.1 ping statistics ---", pause: 300 },
      "3 packets transmitted, 3 received, {g}0% packet loss{/}, time 2003ms",
    ] },
    { cmd: "lsblk", out: [
      "NAME        MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS",
      "nvme0n1     259:0    0 931.5G  0 disk",
      "├─nvme0n1p1 259:1    0   512M  0 part /boot/efi",
      "├─nvme0n1p2 259:2    0 899.0G  0 part /",
      "└─nvme0n1p3 259:3    0    32G  0 part [SWAP]",
      "sda           8:0    0   1.8T  0 disk",
      "└─sda1        8:1    0   1.8T  0 part /srv/vms",
    ] },
    { cmd: "df -h", out: [
      "Filesystem      Size  Used Avail Use% Mounted on",
      "udev             16G     0   16G   0% /dev",
      "tmpfs           3.2G  1.9M  3.2G   1% /run",
      "/dev/nvme0n1p2  885G  214G  626G  26% /",
      "/dev/nvme0n1p1  511M  5.9M  506M   2% /boot/efi",
      "/dev/sda1       1.8T  612G  1.2T  35% /srv/vms",
    ] },
    { cmd: "du -sh /* 2>/dev/null", out: [
      "1.4M    /bin",
      "312M    /boot",
      "18M     /etc",
      "96G     /home",
      "4.2G    /opt",
      "612G    /srv",
      "11G     /usr",
      "7.8G    /var",
    ] },
    { cmd: "free -h", out: [
      "               total        used        free      shared  buff/cache   available",
      "Mem:            31Gi       7.4Gi        16Gi       412Mi       8.1Gi        23Gi",
      "Swap:           31Gi          0B        31Gi",
    ] },
    { cmd: "sudo apt-get check", out: [
      "Reading package lists... Done",
      "Building dependency tree... Done",
      "Reading state information... Done",
    ] },
    { cmd: "sudo dpkg --audit", out: [] },
    { cmd: "systemctl status", out: [
      "● linux-labs",
      "    State: {g}running{/}",
      "    Units: 312 loaded (incl. loaded aliases)",
      "     Jobs: 0 queued",
      "   Failed: 0 units",
      "    Since: Mon 2026-10-20 03:08:44 EDT; 1 month 11 days ago",
      "  systemd: 257.8-1",
    ] },
    { cmd: "systemctl --failed", out: [
      "  UNIT LOAD ACTIVE SUB DESCRIPTION",
      " ",
      "0 loaded units listed.",
    ] },
    { cmd: "top", out: [
      "top - 09:21:30 up 41 days,  6:12,  2 users,  load average: 0.21, 0.22, 0.19",
      "Tasks: 341 total,   1 running, 340 sleeping,   0 stopped,   0 zombie",
      "%Cpu(s):  2.1 us,  0.8 sy,  0.0 ni, 96.9 id,  0.1 wa,  0.0 hi,  0.1 si",
      "MiB Mem :  31862.4 total,  16384.2 free,   7577.9 used,   8291.3 buff/cache",
      "    PID USER      PR  NI    VIRT    RES  %CPU  %MEM     TIME+ COMMAND",
      "   2214 dave      20   0 5124308 412880   3.3   1.3  52:17.04 gnome-shell",
      "   1873 libvirt+  20   0 4881120 2.1g     1.7   6.6 912:40.11 qemu-system-x86",
      { text: "q", pause: 2600 },
    ] },
    { cmd: "journalctl -p 3 -xb", out: [
      "{d}Dec 01 08:02:11 linux-labs kernel:{/} {o}ACPI BIOS Error (bug): Could not resolve symbol{/}",
      "{d}Dec 01 08:02:14 linux-labs bluetoothd[901]:{/} {o}Failed to set mode: Failed (0x03){/}",
    ] },
    { cmd: "whoami", out: [
      "dave",
    ] },
    { cmd: "w", out: [
      " 09:22:04 up 41 days,  6:13,  2 users,  load average: 0.17, 0.21, 0.19",
      "USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU  WHAT",
      "dave     tty2     -                08:01    1:20m  0.05s  0.04s /usr/libexec/gnome-session-binary",
      "dave     pts/1    10.0.0.15        09:10    0.00s  0.02s  0.00s w",
    ] },
    { cmd: "last -a", out: [
      "dave     pts/1        Tue Dec  1 09:10   still logged in    10.0.0.15",
      "dave     tty2         Tue Dec  1 08:01   still logged in    tty2",
      "reboot   system boot  Mon Oct 20 03:08   still running      6.12.48-amd64",
      "dave     pts/0        Sun Oct 19 21:44 - 23:02  (01:18)     10.0.0.15",
    ] },
    { cmd: "sudo -l", out: [
      "Matching Defaults entries for dave on linux-labs:",
      "    env_reset, mail_badpass, use_pty",
      " ",
      "User dave may run the following commands on linux-labs:",
      "    (ALL : ALL) ALL",
    ] },
    { cmd: "((1-1)); echo $?", out: [
      "1",
    ] },
  ];

  // Random order, never the same command twice in a row
  function shuffled(last) {
    const list = POOL.slice();
    for (let i = list.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [list[i], list[j]] = [list[j], list[i]];
    }
    if (list.length > 1 && list[0] === last) list.push(list.shift());
    return list;
  }

  const motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  let active = null;

  function el(tag, cls, text) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text) node.textContent = text;
    return node;
  }

  // Turn "{g}UP{/} rest" into colored spans
  function colorize(row, text) {
    const parts = text.split(/(\{[gbmod]\}.*?\{\/\})/);
    for (const part of parts) {
      const m = part.match(/^\{([gbmod])\}(.*)\{\/\}$/);
      if (m) row.append(el("span", "pt-c-" + m[1], m[2]));
      else if (part) row.append(document.createTextNode(part));
    }
  }

  function buildTerminal() {
    const term = el("div", "pt-term");
    const bar = el("div", "pt-term__bar");
    bar.append(el("span"), el("span"), el("span"), el("em", "", "dave@linux-labs: ~"));
    const screen = el("pre", "pt-term__screen");
    term.append(bar, screen);
    return { term, screen };
  }

  function mount(host) {
    host.setAttribute("aria-hidden", "true");
    host.classList.add("pt-terminal--" + STYLE);
    host.textContent = "";
    const { term, screen } = buildTerminal();
    if (STYLE === "laptop") {
      const lid = el("div", "pt-laptop__lid");
      lid.append(el("i", "pt-laptop__cam"), term);
      host.append(lid, el("div", "pt-laptop__base"));
    } else {
      host.append(term);
    }
    return {
      host,
      screen,
      timer: 0,
      lines: [{ prompt: true, text: "" }],
      queue: [FIRST],
      typed: 0,
      outIndex: -1,
    };
  }

  function render(t) {
    const shown = t.lines.slice(-MAX_LINES);
    t.screen.textContent = "";
    shown.forEach((line, i) => {
      const row = el("div");
      if (line.prompt) {
        row.append(el("b", "", PROMPT), document.createTextNode(line.text));
        if (i === shown.length - 1) row.append(el("u", "", " "));
      } else {
        colorize(row, line.text);
      }
      t.screen.append(row);
    });
  }

  function outputLine(o) {
    return typeof o === "string" ? { text: o, pause: 0 } : o;
  }

  function tick(t) {
    const s = t.queue[0];
    let delay;
    if (t.outIndex < 0) {
      // typing the command into the open prompt (always the last line)
      t.typed++;
      t.lines[t.lines.length - 1].text = s.cmd.slice(0, t.typed);
      if (t.typed >= s.cmd.length) {
        t.outIndex = 0;
        delay = 600;
      } else {
        delay = 60 + Math.random() * 80;
      }
    } else if (t.outIndex < s.out.length) {
      // print output; lines with a pause appear one by one (like a log)
      while (t.outIndex < s.out.length) {
        const o = outputLine(s.out[t.outIndex]);
        t.lines.push({ text: o.text });
        t.outIndex++;
        const next = s.out[t.outIndex];
        if (next && outputLine(next).pause) {
          delay = outputLine(next).pause;
          break;
        }
      }
      if (t.outIndex >= s.out.length) delay = 400;
    } else {
      t.lines.push({ prompt: true, text: "" });
      t.lines = t.lines.slice(-MAX_LINES);
      const done = t.queue.shift();
      if (!t.queue.length) t.queue = shuffled(done);
      t.typed = 0;
      t.outIndex = -1;
      delay = 1800;
    }
    render(t);
    t.timer = setTimeout(() => tick(t), delay);
  }

  function fullSession(t) {
    t.lines = [];
    [FIRST, POOL[0]].forEach((s) => {
      t.lines.push({ prompt: true, text: s.cmd });
      s.out.forEach((o) => t.lines.push({ text: outputLine(o).text }));
    });
    t.lines.push({ prompt: true, text: "" });
    render(t);
  }

  function play() {
    if (!active) return;
    clearTimeout(active.timer);
    if (!active.host.isConnected) {
      active = null;
      return;
    }
    if (motionQuery.matches) {
      fullSession(active);
      return;
    }
    if (!document.hidden) {
      const t = active;
      t.timer = setTimeout(() => tick(t), 500);
    }
  }

  function update() {
    if (active) {
      clearTimeout(active.timer);
      active = null;
    }
    const host = document.querySelector(".pt-terminal");
    if (!host) return;
    active = mount(host);
    render(active);
    play();
  }

  document.addEventListener("visibilitychange", play);
  motionQuery.addEventListener("change", play);

  if (typeof document$ !== "undefined") {
    document$.subscribe(update);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", update);
  } else {
    update();
  }
})();

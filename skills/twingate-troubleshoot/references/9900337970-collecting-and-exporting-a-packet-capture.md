---
source: https://help.twingate.com/articles/9900337970-collecting-and-exporting-a-packet-capture
type: help
fetched: 2026-11-29
source_version: 8325f9c6ff195f66ad62675ff7a2bb70c6d350b9326b4bb81a7fbb5f9422f217
trust: official
---

# Page Title
Collecting and exporting a packet capture

## Summary
Explains how to capture network traffic (PCAP) with Wireshark or tcpdump for troubleshooting with Twingate support. Covers standard captures and "rolling" captures, which cap disk usage for intermittent issues.

## Key Information
- Wireshark is a GUI tool for macOS, Windows, and Linux. Download it from the Wireshark download page (https://www.wireshark.org/download.html).
- tcpdump (https://www.tcpdump.org/) is preinstalled on macOS and most Linux distributions.
- Save Wireshark captures in `pcapng` format.
- Reproduce the issue on the capturing machine while the capture runs.
- Rolling captures suit intermittent problems. Twingate support may request one.

## Prerequisites
- Root/sudo access for tcpdump.
- Wireshark installed (GUI route), or tcpdump installed:
  - Debian-based: `sudo apt-get install tcpdump`
  - RPM-based: `sudo yum install tcpdump`

## Step-by-Step

### Standard capture: Wireshark
1. Start Wireshark.
2. Select all interfaces: click the first, then Shift+click the last.
3. Click the start capture button (top left). Accept any "unsupported operation" popups.
4. Reproduce the issue.
5. Click stop capture.
6. File -> Save As, name the file, and choose `pcapng` as the type.

### Standard capture: tcpdump
1. Run: `sudo tcpdump -i any -s 0 -w $(hostname).cap`
2. Reproduce the issue.
3. Stop with Cmd+C (macOS) or Ctrl+C (Linux).
4. The file is saved in the current directory as `<hostname>.cap`.

### Rolling capture: Wireshark
1. Select all active interfaces.
2. Go to Capture > Options, then the Output tab.
3. Choose a folder and filename (e.g. `tg_pcaps`) and configure the rolling file settings (the source shows these in a screenshot, so values are not given).
4. Click Start (bottom right). Accept any error popups.
5. Click stop capture when done. No manual save is needed, and the window can be closed. Files are in the chosen folder.

### Rolling capture: tcpdump
1. Run: `sudo tcpdump -i any -s 0 -w $(hostname).cap -C 100 -W 5 -z root`
2. Stop with Ctrl+C, or by PID if run in the background.
3. Output files are named `<hostname>.cap*`.

## Configuration Values (tcpdump flags)
- `-i any`: capture on all interfaces
- `-s 0`: capture full packets (no truncation)
- `-w <file>`: write to file
- `-C 100`: max 100 MB per file
- `-W 5`: keep at most 5 files, overwriting the oldest
- `-z root`: post-rotate option as given in the source

## Gotchas
- Wireshark may show unsupported-operation popups. Dismiss them and the capture still starts.
- Rolling captures overwrite the oldest file once all 5 are full, so stop the capture soon after the issue occurs.
- When sending rolling PCAPs to Twingate support, share all generated files. Zip them first if they are large.
- The source's note about the standard tcpdump filename (`my_device.cap`) is an example. The actual name comes from `$(hostname)`.

## Related Docs
- Wireshark download page (https://www.wireshark.org/download.html)
- tcpdump (https://www.tcpdump.org/)
#!/usr/bin/env python3
import argparse,json,pathlib,shutil,subprocess,sys
DEVICES={"desktop":(1920,1080,""),"pixel":(412,915,"Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/126 Mobile Safari/537.36"),"iphone":(390,844,"Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Safari/604.1"),"tablet":(820,1180,"")}
def find_browser():
    for name in ["google-chrome","chromium","chromium-browser","chrome","msedge","brave"]:
        if shutil.which(name):return shutil.which(name)
    return None
def build_command(profile="work",device="desktop",url="https://example.com",incognito=False,kiosk=False):
    w,h,ua=DEVICES[device];cmd=[find_browser() or "google-chrome",f"--user-data-dir={pathlib.Path.home()/'.virtual-browser-studio'/profile}",f"--window-size={w},{h}","--no-first-run","--disable-sync"]
    if ua:cmd.append(f"--user-agent={ua}")
    if incognito:cmd.append("--incognito")
    if kiosk:cmd.append("--kiosk")
    cmd.append(url);return cmd
def main():
    a=argparse.ArgumentParser();a.add_argument("--profile",default="work");a.add_argument("--device",default="desktop",choices=list(DEVICES));a.add_argument("--url",default="https://example.com");a.add_argument("--incognito",action="store_true");a.add_argument("--kiosk",action="store_true");a.add_argument("--launch",action="store_true");x=a.parse_args()
    cmd=build_command(x.profile,x.device,x.url,x.incognito,x.kiosk);print(json.dumps({"browser":find_browser(),"command":cmd},indent=2))
    if x.launch:
        if not find_browser():print("Chrome/Chromium not found.");return 1
        subprocess.Popen(cmd)
    return 0
if __name__=="__main__":sys.exit(main())

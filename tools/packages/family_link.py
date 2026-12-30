"""Make a family's private link.  python3 family_link.py "First Last" [hypsm|ten]   (hypsm is the default; ten = 10 schools with Emma L.)"""
import base64, sys
code = base64.urlsafe_b64encode(sys.argv[1].strip().encode()).decode().rstrip("=")
print("https://packages.leagueboundconsulting.com/" + (sys.argv[2] if len(sys.argv) > 2 else "hypsm") + "/" + code)

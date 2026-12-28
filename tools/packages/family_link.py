"""Make a family's private HYPSM link.  python3 family_link.py "First Last" """
import base64, sys
code = base64.urlsafe_b64encode(sys.argv[1].strip().encode()).decode().rstrip("=")
print("https://packages.leagueboundconsulting.com/hypsm/" + code)

import getpass
from total_connect_client import TotalConnectClient
from total_connect_client.const import make_http_endpoint

tc = TotalConnectClient(input("Username: "), getpass.getpass())
for loc_id in tc.locations:
    print(tc)
    r = tc._oauth_session.request(
        "GET", make_http_endpoint(f"api/v1/locations/{loc_id}/garageDoors")
    )
    print(r.status_code, r.headers.get("Content-Type"))
    print(r.text)

    tc.locations[loc_id].get_panel_meta_data()


print(tc)

tc.log_out()



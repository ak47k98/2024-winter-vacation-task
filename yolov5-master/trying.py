import os
import requests
import base64
import json

# 配置基础信息
BASE_URL = os.environ["WINTER_API_BASE_URL"]
APP_ID = os.environ["WINTER_APP_ID"]
APP_SECRET = os.environ["WINTER_APP_SECRET"]


# 生成 Base64 编码的认证信息
def get_base64_credentials(app_id, app_secret):
    credentials = f"{app_id}:{app_secret}"
    base64_credentials = base64.b64encode(credentials.encode()).decode()
    return base64_credentials


# 获取 access_token
def get_access_token(base64_credentials):
    url = f"{BASE_URL}/admin-api/system/oauth2/token"
    headers = {
        "Authorization": f"Basic {base64_credentials}",
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {
        "grant_type": "client_secret"
    }
    response = requests.post(url, headers=headers, data=data)
    print(f"Access Token Response Status Code: {response.status_code}")

    if response.status_code == 200:
        response_data = response.json()
        return response_data.get("data", {}).get("access_token")
    else:
        raise RuntimeError(f"Request failed (HTTP {response.status_code})")


# 获取直播流地址
def get_live_stream_url(access_token, device_sn):
    url = f"{BASE_URL}/open-api/base/live/getRtmp"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    params = {
        "sn": device_sn
    }
    response = requests.get(url, headers=headers, params=params)
    print(f"Live Stream URL Response Status Code: {response.status_code}")

    if response.status_code == 200:
        response_data = response.json()
        if response_data.get("code") == 0:
            return response_data.get("data", {}).get("url")
        else:
            raise Exception(f"Failed to get live stream URL: {response_data.get('msg')}")
    else:
        raise RuntimeError(f"Request failed (HTTP {response.status_code})")


# 主程序
def main():
    # 获取 Base64 编码的认证信息
    base64_credentials = get_base64_credentials(APP_ID, APP_SECRET)

    # 获取 access_token
    access_token = get_access_token(base64_credentials)


    # 获取直播流地址
    device_sn = os.environ["WINTER_DEVICE_SN"]
    return get_live_stream_url(access_token, device_sn)



if __name__ == "__main__":
    main()

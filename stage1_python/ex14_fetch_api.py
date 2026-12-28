import httpx
resp = httpx.get("https://api.github.com/users/mellingerhoffee-beep", timeout=10)
resp.raise_for_status()
data = resp.json()
print("用户名：",data.get("login"))
print("公开仓库数：",data.get("public_repos"))
print("账号创建时间：",data.get("created_at"))



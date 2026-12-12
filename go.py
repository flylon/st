import argparse
import sys
from urllib.parse import quote
import requests

GO_PAGE_URL = "https://xxxx.github.io/st/go.html"
TINYURL_API = "https://tinyurl.com/api-create.php"


def build_go_url(target_url: str, go_base: str = GO_PAGE_URL) -> str:
    cleaned = target_url.strip()
    if not cleaned.startswith(("http://", "https://")):
        raise ValueError("目標網址必須以 http:// 或 https:// 開頭")
    return f"{go_base}?url={quote(cleaned, safe='')}"


def shorten_url(long_url: str, timeout: int = 10) -> str:
    response = requests.get(
        TINYURL_API,
        params={"url": long_url},
        timeout=timeout,
    )
    response.raise_for_status()
    short_url = response.text.strip()
    if not short_url.startswith("http"):
        raise RuntimeError(f"縮網址失敗：{short_url}")
    return short_url


def main() -> None:
    parser = argparse.ArgumentParser(description="將目標網址包入 GitHub Pages go.html 並產生短網址")
    parser.add_argument("target_url", help="你的目標網址（例如 https://example.com/page?a=1&b=2）")
    parser.add_argument("--go-url", default=GO_PAGE_URL, help="你的 go.html 公開網址")
    parser.add_argument("--timeout", type=int, default=10, help="逾時秒數（預設 10）")
    args = parser.parse_args()

    try:
        wrapped = build_go_url(args.target_url, go_base=args.go_url)
        short_url = shorten_url(wrapped, timeout=args.timeout)
        print(short_url)
    except Exception as exc:
        print(f"錯誤：{exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
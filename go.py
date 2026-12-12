import argparse
import sys
import requests


def shorten_with_tinyurl(long_url: str, timeout: int = 10) -> str:
    endpoint = "https://tinyurl.com/api-create.php"
    response = requests.get(
        endpoint,
        params={"url": long_url},
        timeout=timeout,
    )
    response.raise_for_status()
    short_url = response.text.strip()
    if not short_url.startswith("http"):
        raise RuntimeError(f"縮網址失敗（回應內容）：{short_url}")
    return short_url


def main() -> None:
    parser = argparse.ArgumentParser(description="將長網址轉換為 TinyURL 短網址")
    parser.add_argument("url", help="要縮短的長網址（例如 https://example.com）")
    parser.add_argument("--timeout", type=int, default=10, help="請求逾時秒數（預設 10 秒）")
    args = parser.parse_args()

    try:
        short_url = shorten_with_tinyurl(args.url, timeout=args.timeout)
        print(short_url)
    except Exception as exc:
        print(f"錯誤：{exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
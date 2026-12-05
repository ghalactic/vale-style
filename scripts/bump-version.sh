set -euo pipefail

# Reads the latest version from CHANGELOG.md headings and updates the
# package install URL in README.md to reference that specific tag.

version=$(grep -m1 '^## \[' CHANGELOG.md | sed 's/^## \[\([^]]*\)\].*/\1/')

if [[ -z "$version" ]]; then
  echo "error: could not find a version heading in CHANGELOG.md" >&2
  exit 1
fi

url_pattern='/releases/([^/]+/download|download/[^/]+)/Ghalactic\.zip'
expected_url="/releases/download/${version}/Ghalactic.zip"

if [[ "${1:-}" == "--check" ]]; then
  actual_url=$(grep -m1 -oE "$url_pattern" README.md || true)

  if [[ "$actual_url" != "$expected_url" ]]; then
    echo "error: README.md install URL doesn't match the latest version" >&2
    echo "expected: $expected_url" >&2
    echo "actual: $actual_url" >&2
    exit 1
  fi

  echo "README.md install URL is up to date"
  exit 0
fi

echo "Latest version: $version"

# Replace any /releases/.../download/ URL with the versioned one
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
sed -E \
  "s#${url_pattern}#${expected_url}#" \
  README.md > "$tmp"
mv "$tmp" README.md
trap - EXIT

echo "Updated README.md install URL to $version"

#!/bin/bash
# Claude in Chrome 도구를 쓸 때 운영자 MacBook Air의 Chrome만 쓰도록 막는 PreToolUse 훅.
# 규칙 원문: YouTube(유튜브)/CLAUDE.md "브라우저 작업 (Chrome)"
# 운영자 Mac의 deviceId가 바뀌면 아래 ALLOWED와 위 CLAUDE.md를 함께 고친다.
ALLOWED="3d0889fa-cd9a-4bd2-96e0-eca4e95ef24a"

input=$(tr -d '\n')
field() { printf '%s' "$input" | sed -n "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"; }
tool=$(field tool_name)
session=$(field session_id)
marker="${TMPDIR:-/tmp}/claude-chrome-ok-${session:-none}"

case "$tool" in
  *list_connected_browsers|*tabs_context_mcp)
    exit 0 ;;
  *select_browser)
    if [ "$(field deviceId)" = "$ALLOWED" ]; then
      touch "$marker"; exit 0
    fi
    echo "막음: MacBook Air(macOS) Chrome만 쓸 수 있습니다. deviceId $ALLOWED 로 select_browser 하세요. 목록에 없으면 운영자에게 먼저 물으세요." >&2
    exit 2 ;;
  *)
    [ -f "$marker" ] && exit 0
    echo "막음: Chrome 창을 열거나 조작하기 전에 list_connected_browsers로 목록을 보고 select_browser(deviceId $ALLOWED, MacBook Air)로 먼저 고르세요. 목록에 없으면 운영자에게 먼저 물으세요." >&2
    exit 2 ;;
esac

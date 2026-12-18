#!/usr/bin/env bash
set +x
set -euo pipefail
umask 077

settings_error() {
    printf '%s\n' '--settings 옵션을 지정하세요.' >&2
    exit 1
}
fail() { printf '%s\n' "$1" >&2; exit 1; }

has_settings=0
expect_value=0
reauth=0
past_separator=0
args=()
for arg in "$@"; do
    if (( past_separator )); then
        args+=("$arg")
        continue
    fi
    if (( expect_value )); then
        [[ -n "$arg" && "$arg" != -* ]] || settings_error
        expect_value=0
        has_settings=1
    else
        case "$arg" in
            --) past_separator=1 ;;
            --reauth) reauth=1; continue ;;
            --settings) expect_value=1 ;;
            --settings=*) [[ -n "${arg#--settings=}" ]] || settings_error
                          has_settings=1 ;;
        esac
    fi
    args+=("$arg")
done
(( has_settings && !expect_value )) || settings_error
command -v claude >/dev/null 2>&1 || fail 'Claude Code 실행 명령을 찾을 수 없습니다.'

if (( reauth )) || [[ -z "${ANTHROPIC_AUTH_TOKEN:-}" ]]; then
    config_dir="$HOME/.config/codebasic"
    key_file="$config_dir/claude-token"
    [[ ! -L "$config_dir" && ! -L "$key_file" ]] || fail '인증 경로의 심볼릭 링크는 사용할 수 없습니다.'
    if [[ -e "$config_dir" ]]; then
        [[ -d "$config_dir" && -O "$config_dir" ]] || fail '인증 디렉터리의 소유자 또는 형식이 올바르지 않습니다.'
        chmod 700 "$config_dir"
    fi
    if [[ -e "$key_file" ]]; then
        [[ -f "$key_file" && -O "$key_file" ]] || fail '인증 파일의 소유자 또는 형식이 올바르지 않습니다.'
    fi
    if (( !reauth )) && [[ -f "$key_file" ]]; then
        chmod 600 "$key_file"
        IFS= read -r ANTHROPIC_AUTH_TOKEN < "$key_file" || fail '저장 키를 읽을 수 없습니다. --reauth로 다시 입력하세요.'
        [[ -n "$ANTHROPIC_AUTH_TOKEN" ]] || fail '저장 키가 비어 있습니다. --reauth로 다시 입력하세요.'
    else
        [[ -t 0 ]] || fail '터미널에서 실행하거나 ANTHROPIC_AUTH_TOKEN을 설정하세요.'
        printf '%s' '발급받은 API 키를 입력하세요: ' >&2
        if ! IFS= read -rs ANTHROPIC_AUTH_TOKEN || [[ -z "$ANTHROPIC_AUTH_TOKEN" ]]; then
            printf '\n%s\n' 'API 키를 입력하지 않아 종료합니다.' >&2
            exit 1
        fi
        printf '\n' >&2
        mkdir -p "$config_dir"
        [[ ! -L "$config_dir" && -d "$config_dir" && -O "$config_dir" && ! -L "$key_file" ]] ||
            fail '인증 경로가 올바르지 않습니다.'
        chmod 700 "$config_dir"
        temp_key=$(mktemp "$config_dir/.claude-token.XXXXXX")
        trap 'rm -f -- "$temp_key"' EXIT
        printf '%s\n' "$ANTHROPIC_AUTH_TOKEN" > "$temp_key"
        chmod 600 "$temp_key"
        [[ ! -L "$key_file" && ! -d "$key_file" ]] || fail '인증 파일 경로가 올바르지 않습니다.'
        mv -f -- "$temp_key" "$key_file"
        trap - EXIT
    fi
fi

export ANTHROPIC_AUTH_TOKEN
unset ANTHROPIC_API_KEY
exec claude "${args[@]}"

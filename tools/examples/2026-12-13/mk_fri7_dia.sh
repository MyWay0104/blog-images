#!/bin/bash
# 금요일(12/18) 글의 도식과 공식 문서 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_fri7.py. 이 글에는 터미널 화면이 없다(직접 실행한 내용이 없음)
set -e
O=/home/claude/out/fri; C=/home/claude/work/cap7
python3 shot.py j_02.html "$O/금_02_도식_이름은_먼저_정의는_나중에.png" 1080
python3 crop.py "$C/fri_mcp_scale.jpg" "$O/금_03_ClaudeCode문서_Scale_with_MCP_tool_search.png" 160 484
python3 crop.py "$C/fri_glossary_toolsearch.jpg" "$O/금_04_ClaudeCode문서_용어집_MCP_Tool_Search.png" 164 352
python3 shot.py j_05.html "$O/금_05_도식_Tool_Search의_흐름.png" 1080
python3 crop.py "$C/fri_mcp_enable_table.jpg" "$O/금_06_ClaudeCode문서_ENABLE_TOOL_SEARCH_표.png" 6 650
python3 shot.py j_07.html "$O/금_07_도식_값에_따라_올라가는_것.png" 1080
python3 crop.py "$C/fri_mcp_alwaysload.jpg" "$O/금_08_ClaudeCode문서_alwaysLoad.png" 44 620
python3 crop.py "$C/fri_costs_overhead.jpg" "$O/금_09_ClaudeCode문서_Reduce_MCP_server_overhead.png" 164 456
python3 crop.py "$C/fri_changelog_217.jpg" "$O/금_10_ClaudeCode문서_changelog_2_1_7.png" 8 420
python3 shot.py j_11.html "$O/금_11_도식_기본값의_변화.png" 1080
python3 shot.py j_12.html "$O/금_12_정리카드.png" 1080

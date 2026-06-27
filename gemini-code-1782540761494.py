import streamlit as st

# 페이지 레이아웃 설정
st.set_page_config(page_title="국어 서·논술형 자동 채점 시스템", layout="wide")
st.title("📝 2회 시험 대비 국어 서·논술형 자동 채점 시스템")
st.caption("교과 개념: 다양한 설명 방법 & 매체의 복합양식성 (실전 적용 1~3세트)")

# -------------------------------------------------------------------------
# [채점 핵심 알고리즘 정의]
# -------------------------------------------------------------------------

def score_set_1(ans1, ans2, ans3, score_method_1, score_method_2, s1, s1_e, c1, c1_e):
    results = {}
    # 서논술형 1 채점
    if any(w in ans1 for w in ["쉬운", "취미", "노력", "친숙", "단순"]):
        results["1-1"] = "✅ 만점 (2점): 과제 조건 특성 만족."
    else:
        results["1-1"] = "❌ 오답 (0점): '비교적 쉬운' 또는 '노력이 필요 없는' 조건 누락."
    if any(w in ans2 for w in ["혼자", "스스로", "차분하게", "집중"]):
        results["1-2"] = "✅ 만점 (2점): 환경 행동 지침 만족."
    else:
        results["1-2"] = "❌ 오답 (0점): '혼자 집중하는 시간을 가진다'의 의미 부족."
    if "사회적억제" in ans3.replace(" ", ""):
        results["1-3"] = "✅ 만점 (2점): 용어 정확히 일치함."
    else:
        results["1-3"] = "❌ 오답 (0점): 정확한 현상 명칭인 '사회적 억제'가 아님."

    # 서논술형 2 채점 (오개념 필터 및 설명방법 교차 검증)
    if "혼자" in score_method_1 or "함께" in score_method_2:
        results["2"] = "❌ 오답 (0점): 오개념 감점! 과제 난이도에 따른 매칭 방향이 정반대로 서술됨."
    else:
        v1 = any(w in score_method_1 for w in ["예를 들어", "예를 들면", "예시로"]) and ("(예시)" in score_method_1 or "예시" in score_method_1)
        v2 = any(w in score_method_2 for w in ["반면", "이와 달리", "대조적으로", "반대로"]) and ("(대조)" in score_method_2 or "대조" in score_method_2)
        if v1 and v2: results["2"] = "✅ 만점 (4점): 지문 일치성 및 예시/대조 조건 완벽 충족."
        else: results["2"] = "❌ 오답 (0점): 문장 내 설명 방법 유효어 혹은 끝부분 괄호 명칭 표기 오류/누락."

    # 서논술형 3 채점
    cond_v = any(w in s1 for w in ["혼자", "방", "독서실", "차분"]) and any(w in s1_e for w in ["전달", "시각적", "이해"])
    cond_c = any(w in c1 for w in ["시계", "초침", "클래식", "차분", "조용"]) and any(w in c1_e for w in ["강조", "부각", "몰입"])
    if cond_v and cond_c: results["3"] = "✅ 만점 (4점): 시각/청각 연출 계획과 지문 근거 효과 유기적 결합 완료."
    else: results["3"] = "❌ 오답 (0점): 어려운 과제의 정적 특성이 연출에 반영되지 않았거나 인과적 효과 서술 미흡."
    return results

def score_set_2(ans1, ans2, ans3, score_method_1, score_method_2, s2, s2_e, c2, c2_e):
    results = {}
    if any(w in ans1 for w in ["고여 있는 물", "고여있는"]): results["1-1"] = "✅ 만점 (2점): 비유 표현 통과."
    else: results["1-1"] = "❌ 오답 (0점): '고여 있는 물' 의미 누락."
    if any(w in ans2 for w in ["이동하지", "머물러", "멈춰"]): results["1-2"] = "✅ 만점 (2점): 전하 상태 통과."
    else: results["1-2"] = "❌ 오답 (0점): '이동하지 않고 머물러 있음' 누락."
    if "위험하지" in ans3: results["1-3"] = "✅ 만점 (2점): 결론 방향 확인 통과."
    else: results["1-3"] = "❌ 오답 (0점): '위험하지 않다'의 의미 부재."

    if "실생활 전기가 고여" in score_method_2 or "정전기가 흐르는" in score_method_2:
        results["2"] = "❌ 오답 (0점): 오개념 감점! 물의 비유 매칭 관계 역전 현상 발생."
    else:
        v1 = any(w in score_method_1 for w in ["이란", "뜻한다", "말한다"]) and ("(정의)" in score_method_1 or "정의" in score_method_1)
        v2 = any(w in score_method_2 for w in ["반면", "이와 달리", "차이"]) and ("(대조)" in score_method_2 or "대조" in score_method_2)
        if v1 and v2: results["2"] = "✅ 만점 (4점): 정의와 대조 구문 성립 및 흐름 논리성 통과."
        else: results["2"] = "❌ 오답 (0점): 조건문 조건(설명 방법 특성 및 괄호 표기) 미충족."

    cond_v = any(w in s2 for w in ["호수", "댐", "고여", "정적"]) and any(w in s2_e for w in ["확인", "쉽게", "비유"])
    cond_c = any(w in c2 for w in ["고요", "적막", "조용한"]) and any(w in c2_e for w in ["한자", "정(靜)", "뜻", "강조"])
    if cond_v and cond_c: results["3"] = "✅ 만점 (4점): 정적인 매체 대비 유효성 확인 및 텍스트 인용 합격."
    else: results["3"] = "❌ 오답 (0점): 연출에 역동적 요소가 섞였거나 한자 뜻 근거가 본문에 누락됨."
    return results

def score_set_3(ans1, ans2, ans3, score_method_1, score_method_2, s3, s3_e, c3, c3_e):
    results = {}
    if any(w in ans1 for w in ["로봇", "피겨", "실수 없이", "완벽"]): results["1-1"] = "✅ 만점 (2점): 대조 비유 매칭 통과."
    else: results["1-1"] = "❌ 오답 (0점): '로봇의 실수 없는 완벽한 경기' 의미 누락."
    if any(w in ans2 for w in ["감정", "철학", "이야기"]) and any(w in ans2 for w in ["어렵다", "아니다"]): results["1-2"] = "✅ 만점 (2점): 논리적 판단 근거 일치."
    else: results["1-2"] = "❌ 오답 (0점): 예술 부정 판단에 따른 텍스트 근거 부족."
    if any(w in ans3 for w in ["범주", "확장", "상징"]): results["1-3"] = "✅ 만점 (2점): 예술 가치 분석 통과."
    else: results["1-3"] = "❌ 오답 (0점): '예술의 범주 확장' 또는 '상징적 가치' 누락."

    count_elements = sum(1 for w in ["감정", "철학", "경험", "관점", "환경"] if w in score_method_1)
    v1 = (count_elements >= 3) and ("(분석)" in score_method_1 or "분석" in score_method_1)
    v2 = any(w in score_method_2 for w in ["이와 달리", "반면", "차점"]) and ("(대조)" in score_method_2 or "대조" in score_method_2)
    if v1 and v2: results["2"] = "✅ 만점 (4점): 하위 요소 분석 및 인공지능 한계 대조 흐름 완벽함."
    else: results["2"] = "❌ 오답 (0점): 구성 요소 열거 부족 또는 설명 방식 명칭 결여."

    cond_v = any(w in s3 for w in ["땀방울", "열정", "환호", "선수"]) and any(w in s3_e for w in ["감정", "노력", "종합"])
    cond_c = any(w in c3 for w in ["숨소리", "박수", "오케스트라"]) and any(w in c3_e for w in ["대비", "울림", "감동", "극대화"])
    if cond_v and cond_c: results["3"] = "✅ 만점 (4점): 인간 중심 복합양식성 극대화 계획 통과."
    else: results["3"] = "❌ 오답 (0점): 기계적 차가움과의 청각 대비가 없거나 마음의 울림 효과 설명 유실."
    return results

# -------------------------------------------------------------------------
# [Streamlit UI 탭 구성 및 각 문제별 요약 표 렌더링 설정]
# -------------------------------------------------------------------------

tabs = st.tabs(["🎯 실전 적용-1", "⚡ 실전 적용-2", "🤖 실전 적용-3"])

# -------------------------------------------------------------------------
# TAB 1: 실전 적용-1
# -------------------------------------------------------------------------
with tabs[0]:
    st.subheader("🎯 [실전 적용-1] 사회적 촉진과 사회적 억제")
    
    # [서논술형 1] 표 구조 복원
    st.markdown("#### **[서·논술형 1] 윗글을 요약하여 표로 정리하였다. (1)~(3)에 들어갈 내용을 찾아 쓰시오.**")
    table_data_1 = {
        "과제의 특성": ["( 1 )", "지나치게 어렵거나 도전이 필요한 과제"],
        "효율적인 환경 및 방법": ["커피숍, 도서관 등에서 하거나 모임을 만들어 다른 사람들과 함께 함", "( 2 )"],
        "관련된 심리 현상": ["사회적 촉진", "( 3 )"]
    }
    st.table(table_data_1)
    
    col1, col2, col3 = st.columns(3)
    with col1: s1_a1 = st.text_input("빈칸 (1) 답안 입력", key="s1_1", placeholder="예: 비교적 쉬운 취미 생활이나 과제")
    with col2: s1_a2 = st.text_input("빈칸 (2) 답안 입력", key="s1_2", placeholder="예: 차분하게 혼자 집중하는 시간을 가짐")
    with col3: s1_a3 = st.text_input("빈칸 (3) 답안 입력", key="s1_3", placeholder="예: 사회적 억제")

    st.markdown("---")
    
    # [서논술형 2] 조건 프레임 추가
    st.markdown("#### **[서·논술형 2] 윗글을 활용하여 '과제 난이도에 따른 효율적인 학습 전략'에 대한 설명문을 작성하려 한다. 주어진 첫 문장에 이어지는 내용인 (1), (2)를 <조건>에 맞추어 작성하시오.**")
    st.markdown("> **주어진 첫 문장:** \n> `과제의 특성과 난이도에 따라 우리의 학습 효율을 높이는 방법은 다르게 적용되어야 한다.`")
    
    # 조건 박스 강조 시각화
    with st.container(border=True):
        st.markdown("**⚠️ <조건>**")
        st.markdown("- ○ 서로 다른 2가지의 설명 방법을 사용하여, 주어진 문장에 이어지는 문장을 (1), (2)에 각각 하나씩 작성할 것.")
        st.markdown("- ○ 윗글에 제시된 내용만을 활용하여 문장을 구성할 것. (지문에 없는 외부 배경지식을 활용할 경우 인정하지 않음.)")
        st.markdown("- ○ 각 문장의 끝에 자신이 사용한 설명 방법의 명칭을 괄호에 넣어 표기할 것. *(예: ~이다. (예시))*")
        
    s1_a2_1 = st.text_area("(1)번 이어서 쓸 문장 입력 (예시 활용)", placeholder="예: 예를 들어, 쉬운 과제는 다른 사람들과 함께 공부하는 것이 효율적이다. (예시)")
    s1_a2_2 = st.text_area("(2)번 이어서 쓸 문장 입력 (대조 활용)", placeholder="예: 반면 지나치게 어려운 과제는 혼자 집중하는 시간을 가지는 것이 좋다. (대조)")

    st.markdown("---")
    
    # [서논술형 3] 발문 및 기획안 복원
    st.markdown("#### **[서·논술형 3] 윗글을 바탕으로 '상황에 맞는 학습 공간 선택법'을 설명하는 영상을 제작하려 한다. 다음 기획안을 보고 물음에 답하시오.**")
    
    with st.container(border=True):
        st.markdown("**📋 [영상 기획안] <보기>**")
        st.markdown("- **주제:** 사회적 촉진과 억제를 활용한 스마트한 공부법")
        st.markdown("- **[장면 1] 쉬운 과제를 할 때**")
        st.markdown("   - *시각 요소:* 백색소음이 있는 밝은 도서관에서 친구들과 가볍게 미소 지으며 공부하는 학생들의 모습을 넓은 화면(풀샷)으로 보여줌.")
        st.markdown("   - *청각 요소:* 경쾌하고 리듬감 있는 배경음악과 함께 사람들의 가벼운 발소리와 책장 넘기는 소리를 깔아줌.")
        st.markdown("- **[장면 2] 어려운 과제를 할 때**")
        st.markdown("   - *시각 요소:* **( Ⓐ )**")
        st.markdown("   - *청각 요소:* **( Ⓑ )**")
    
    with st.container(border=True):
        st.markdown("**⚠️ <조건>**")
        st.markdown("- ○ 윗글을 참고하여 어려운 과제를 할 때 필요한 환경의 특성이 잘 드러나도록 Ⓐ와 Ⓑ에 들어갈 연출 계획을 세울 것.")
        st.markdown("- ○ 자신이 설정한 시각/청각 요소가 글의 내용을 전달하는 데 어떤 효과가 있는지 각각 서술할 것.")

    col_v, col_c = st.columns(2)
    with col_v:
        s1_v = st.text_input("(1) 시각 요소(Ⓐ) 계획", placeholder="혼자 방 안에서 공부하는 모습")
        s1_v_e = st.text_area("시각 요소(Ⓐ)의 효과 서술", placeholder="혼자 집중하는 환경이 필요하다는 지문의 내용을 시각적으로 전달한다.")
    with col_c:
        s1_c = st.text_input("(2) 청각 요소(Ⓑ) 계획", placeholder="시계 초침 소리나 차분한 클래식 음악")
        s1_c_e = st.text_area("청각 요소(Ⓑ)의 효과 서술", placeholder="차분하게 몰입할 수 있는 환경적 특성을 청각적으로 강조한다.")

    if st.button("🚀 세트 1 채점 결과 확인"):
        res = score_set_1(s1_a1, s1_a2, s1_a3, s1_a2_1, s1_a2_2, s1_v, s1_v_e, s1_c, s1_c_e)
        st.markdown("### 📊 결과 리포트")
        st.write(f"- **[서·논술형 1] (1):** {res['1-1']}\n- **[서·논술형 1] (2):** {res['1-2']}\n- **[서·논술형 1] (3):** {res['1-3']}")
        st.write(f"- **[서·논술형 2] 결과:** {res['2']}")
        st.write(f"- **[서·논술형 3] 결과:** {res['3']}")

# -------------------------------------------------------------------------
# TAB 2: 실전 적용-2
# -------------------------------------------------------------------------
with tabs[1]:
    st.subheader("⚡ [실전 적용-2] 겨울철 불청객 '정전기'")
    
    st.markdown("#### **[서·논술형 1] 윗글을 요약하여 표로 정리하였다. (1)~(3)에 들어갈 내용을 찾아 쓰시오.**")
    table_data_2 = {
        "대상": ["실생활 전기", "정전기"],
        "물의 상태에 비유": ["흐르는 물", "( 1 )"],
        "전하의 상태": ["전하가 이동함", "( 2 )"],
        "위험성": ["감전 등의 위험이 있음", "( 3 )"]
    }
    st.table(table_data_2)
    
    col1, col2, col3 = st.columns(3)
    with col1: s2_a1 = st.text_input("빈칸 (1) 답안 입력 ", key="s2_1", placeholder="예: 높은 곳에 고여 있는 물")
    with col2: s2_a2 = st.text_input("빈칸 (2) 답안 입력 ", key="s2_2", placeholder="예: 전하가 이동하지 않고 머물러 있음")
    with col3: s2_a3 = st.text_input("빈칸 (3) 답안 입력 ", key="s2_3", placeholder="예: 위험하지 않음")

    st.markdown("---")
    
    st.markdown("#### **[서·논술형 2] 윗글을 활용하여 '정전기의 특징'에 대한 설명문을 작성하려 한다. 주어진 첫 문장에 이어지는 내용인 (1), (2)를 <조건>에 맞추어 작성하시오.**")
    st.markdown("> **주어진 첫 문장:** \n> `겨울철에 흔히 겪는 정전기는 우리가 평소 집에서 사용하는 전기와는 다른 뚜렷한 특징이 있다.`")
    
    with st.container(border=True):
        st.markdown("**⚠️ <조건>**")
        st.markdown("- ○ 주어진 문장에 이어지는 문장을 (1), (2)에 각각 하나씩 작성할 것.")
        st.markdown("- ○ (1)과 (2)에는 서로 다른 설명 방법이 1가지 이상 활용되어야 하며, 각 문장에 사용된 설명 방법의 명칭을 괄호에 넣어 문장 끝에 기재할 것.")
        st.markdown("- ○ 윗글에 제시된 내용만을 활용하여 문장을 구성할 것 및 논리적 흐름을 갖고 이어지도록 할 것.")
        
    s2_a2_1 = st.text_area("(1)번 이어서 쓸 문장 입력 (정의 활용)", placeholder="예: 정전기란 전하가 정지 상태로 있어 그 분포가 시간적으로 변화하지 않는 전기를 말한다. (정의)")
    s2_a2_2 = st.text_area("(2)번 이어서 쓸 문장 입력 (대조 활용)", placeholder="예: 우리가 실생활에서 쓰는 전기가 흐르는 물이라면 정전기는 고여 있는 물과 같아서 위험하지 않다는 차이가 있다. (대조)")

    st.markdown("---")
    
    st.markdown("#### **[서·논술형 3] 윗글을 바탕으로 '정전기의 특징'을 설명하는 영상을 제작하려 한다. 다음 기획안을 보고 물음에 답하시오.**")
    
    with st.container(border=True):
        st.markdown("**📋 [영상 기획안] <보기>**")
        st.markdown("- **주제:** 전압은 높지만 위험하지 않은 정전기의 비밀")
        st.markdown("- **[장면 1] 실생활 전기 (흐르는 물)**")
        st.markdown("   - *시각 요소:* 거대한 폭포수가 콸콸 쏟아져 내려오며 물레방아를 힘차게 돌리는 역동적인 그래픽을 보여줌.")
        st.markdown("   - *청각 요소:* 물이 거세게 부딪히는 웅장하고 큰 소리를 배경음으로 사용함.")
        st.markdown("- **[장면 2] 정전기 (고여 있는 물)**")
        st.markdown("   - *시각 요소:* **( Ⓐ )**")
        st.markdown("   - *청각 요소:* **( Ⓑ )**")
        
    with st.container(border=True):
        st.markdown("**⚠️ <조건>**")
        st.markdown("- ○ 윗글을 바탕으로 정전기의 특성이 잘 드러나도록 Ⓐ와 Ⓑ에 들어갈 연출 계획을 세울 것.")
        st.markdown("- ○ 설정한 시각 및 청각 요소의 연출 효과를 각각 서술하되, 반드시 윗글의 내용을 근거로 포함할 것.")

    col_v2, col_c2 = st.columns(2)
    with col_v2:
        s2_v = st.text_input("(1) 시각 요소(Ⓐ) 계획 ", placeholder="고요하게 고여 있는 물의 그래픽")
        s2_v_e = st.text_area("시각 요소(Ⓐ)의 효과 서술 ", placeholder="전하가 이동하지 않고 머물러 있는 특성을 시각적으로 쉽게 이해시킨다.")
    with col_c2:
        s2_c = st.text_input("(2) 청각 요소(Ⓑ) 계획 ", placeholder="물소리가 나지 않는 고요한 적막함")
        s2_c_e = st.text_area("청각 요소(Ⓑ)의 효과 서술 ", placeholder="'움직이지 않아 조용하다'는 한자의 뜻처럼 정적인 특성을 강조한다.")

    if st.button("🚀 세트 2 채점 결과 확인"):
        res = score_set_2(s2_a1, s2_a2, s2_a3, s2_a2_1, s2_a2_2, s2_v, s2_v_e, s2_c, s2_c_e)
        st.markdown("### 📊 결과 리포트")
        st.write(f"- **[서·논술형 1] (1):** {res['1-1']}\n- **[서·논술형 1] (2):** {res['1-2']}\n- **[서·논술형 1] (3):** {res['1-3']}")
        st.write(f"- **[서·논술형 2] 결과:** {res['2']}")
        st.write(f"- **[서·논술형 3] 결과:** {res['3']}")

# -------------------------------------------------------------------------
# TAB 3: 실전 적용-3
# -------------------------------------------------------------------------
with tabs[2]:
    st.subheader("🤖 [실전 적용-3] 생성형 인공지능 그림과 인간의 예술")
    
    st.markdown("#### **[서·논술형 1] 윗글을 요약하여 표로 정리하였다. (1)~(3)에 들어갈 내용을 찾아 쓰시오.**")
    table_data_3 = {
        "대상": ["인간의 예술", "인공 지능의 예술"],
        "올림픽 경기에 비유": ["인간 선수의 노력과 열정이 담긴 올림픽 경기", "( 1 )"],
        "예술로 볼 수 있는가 (근거 포함)": ["작가의 경험, 관점, 환경이 담겨 있으므로 예술이다.", "( 2 )"],
        "예술로서의 가치": ["감상자에게 남다른 감동을 줌", "( 3 )"]
    }
    st.table(table_data_3)
    
    col1, col2, col3 = st.columns(3)
    with col1: s3_a1 = st.text_input("빈칸 (1) 답안 입력  ", key="s3_1", placeholder="예: 로봇이 실수 없이 완벽하게 해내는 피겨 경기")
    with col2: s3_a2 = st.text_input("빈칸 (2) 답안 입력  ", key="s3_2", placeholder="예: 감정이나 철학이 없으므로 예술로 보기 어렵다.")
    with col3: s3_a3 = st.text_input("빈칸 (3) 답안 입력  ", key="s3_3", placeholder="예: 예술의 범주 확장 및 상징적 가치")

    st.markdown("---")
    
    st.markdown("#### **[서·논술형 2] 윗글을 활용하여 '인공 지능이 그린 그림을 바라보는 시각'에 대한 설명문을 작성하려 한다. 주어진 첫 문장에 이어지는 내용인 (1), (2)를 <조건>에 맞추어 작성하시오.**")
    st.markdown("> **주어진 첫 문장:** \n> `인공 지능이 그린 그림이 늘어나는 요즘, 우리는 이 작품들을 어떤 눈으로 바라봐야 할지 올바르게 생각해야 한다.`")
    
    with st.container(border=True):
        st.markdown("**⚠️ <조건>**")
        st.markdown("- ○ 주어진 문장에 이어지는 문장을 (1), (2)에 각각 하나씩 작성할 것.")
        st.markdown("- ○ (1)과 (2)에는 서로 다른 설명 방법이 1가지 이상 활용되어야 하며, 각 문장에 사용된 설명 방법의 명칭을 괄호에 넣어 문장 끝에 기재할 것.")
        st.markdown("- ○ 윗글에 제시된 내용만을 활용하여 문장을 구성할 것 및 논리적 흐름을 갖고 이어지도록 할 것.")
        
    s3_a2_1 = st.text_area("(1)번 이어서 쓸 문장 입력 (분석 활용)", placeholder="예: 인간의 예술 작품에는 작가의 고유한 감정, 철학, 삶의 경험, 세상을 보는 관점이 종합적으로 담겨 있다. (분석)")
    s3_a2_2 = st.text_area("(2)번 이어서 쓸 문장 입력 (대조 활용)", placeholder="예: 이와 달리 인공 지능은 감정이 없고 독자적인 철학이 없어 예술로 보기 어렵다. (대조)")

    st.markdown("---")
    
    st.markdown("#### **[서·논술형 3] 윗글을 바탕으로 '인공 지능이 그린 그림을 바라보는 시각'을 설명하는 영상을 제작하려 한다. 다음 기획안을 보고 물음에 답하시오.**")
    
    with st.container(border=True):
        st.markdown("**📋 [영상 기획안] <보기>**")
        st.markdown("- **주제:** 인간의 감정이 담긴 진정한 예술의 가치")
        st.markdown("- **[장면 1] 감정이 없는 완벽한 기술**")
        st.markdown("   - *시각 요소:* 로봇이 한 번의 실수 없이 완벽하게 피겨 스케이팅을 해내지만 우리의 마음을 울리지는 못하는 동영상을 보여줌.")
        st.markdown("   - *청각 요소:* 기계음이나 일정한 박자의 메트로놈 소리를 깔아 차갑고 정형화된 분위기를 조성함.")
        st.markdown("- **[장면 2] 마음에 울림을 주는 진정한 예술**")
        st.markdown("   - *시각 요소:* **( Ⓐ )**")
        st.markdown("   - *청각 요소:* **( Ⓑ )**")
        
    with st.container(border=True):
        st.markdown("**⚠️ <조건>**")
        st.markdown("- ○ 윗글을 바탕으로 인간이 만들어내는 예술의 특성이 잘 드러나도록 Ⓐ와 Ⓑ에 들어갈 연출 계획을 세울 것.")
        st.markdown("- ○ 설정한 시각 및 청각 요소의 연출 효과를 각각 서술하되, 반드시 윗글의 내용을 근거로 포함할 것.")

    col_v3, col_c3 = st.columns(2)
    with col_v3:
        s3_v = st.text_input("(1) 시각 요소(Ⓐ) 계획  ", placeholder="인간 선수가 열정적으로 연기하는 모습과 관객들의 표정")
        s3_v_e = st.text_area("시각 요소(Ⓐ)의 효과 서술  ", placeholder="인간 예술에는 노력과 고유한 감정이 담겨 예술로 인정받는다는 점을 전달한다.")
    with col_c3:
        s3_c = st.text_input("(2) 청각 요소(Ⓑ) 계획  ", placeholder="선수의 거친 숨소리와 우렁찬 관객의 환호성")
        s3_c_e = st.text_area("청각 요소(Ⓑ)의 효과 서술  ", placeholder="장면 1의 기계음과 대비하여 인간 예술이 감상자에게 주는 내면의 울림을 극대화한다.")

    if st.button("🚀 세트 3 채점 결과 확인"):
        res = score_set_3(s3_a1, s3_a2, s3_a3, s3_a2_1, s3_a2_2, s3_v, s3_v_e, s3_c, s3_c_e)
        st.markdown("### 📊 결과 리포트")
        st.write(f"- **[서·논술형 1] (1):** {res['1-1']}\n- **[서·논술형 1] (2):** {res['1-2']}\n- **[서·논술형 1] (3):** {res['1-3']}")
        st.write(f"- **[서·논술형 2] 결과:** {res['2']}")
        st.write(f"- **[서·논술형 3] 결과:** {res['3']}")
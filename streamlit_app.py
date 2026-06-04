import streamlit as st

st.set_page_config(
    page_title="카페어디가",
    page_icon="☕",
    layout="wide"
    
)

st.title("☕ 카페어디가")

st.image(
    "건대지도.png",
    width=600
)

# =====================================
# 블록 데이터
# =====================================

blocks = {

# 건대입구역 6번
1:["건대입구역 6번 1구역","건대입구역 6번",1474,516,3,1100,3,3],
2:["건대입구역 6번 2구역","건대입구역 6번",1256,415,1,980,2,1],
3:["건대입구역 6번 3구역","건대입구역 6번",925,640,2,1200,0,0],
4:["건대입구역 6번 4구역","건대입구역 6번",3120,531,0,1100,3,0],
5:["건대입구역 6번 5구역","건대입구역 6번",22470,402,2,766,1,0],
6:["건대입구역 6번 6구역","건대입구역 6번",13303,497,5,971,4,0],
7:["건대입구역 6번 7구역","건대입구역 6번",591,620,6,1000,2,0],

# 건대입구역 1번
8:["건대입구역 1번 1구역","건대입구역 1번",1146,590,2,775,1,0],
9:["건대입구역 1번 2구역","건대입구역 1번",3852,500,4,1100,4,0],
10:["건대입구역 1번 3구역","건대입구역 1번",570,390,2,1000,2,0],

# 건대입구역
11:["건대입구역 1구역","건대입구역",932,400,3,1300,13,0],
12:["건대입구역 2구역","건대입구역",635,170,4,580,22,0],
13:["건대입구역 3구역","건대입구역",625,219,0,747,4,0],
14:["건대입구역 4구역","건대입구역",1973,200,2,643,11,24],
15:["건대입구역 5구역","건대입구역",1925,200,2,753,14,7],
16:["건대입구역 6구역","건대입구역",561,247,2,835,9,0],
17:["건대입구역 7구역","건대입구역",2408,215,3,627,6,1],
18:["건대입구역 8구역","건대입구역",5036,285,4,398,34,5]
}


# =====================================
# 큰 블록 데이터
# =====================================

markets = {

"건대입구역 1번":{
"점포수":159,
"신생기업생존률":53.85,
"평균영업기간":3.5,
"개업수":4,
"폐업수":5,
"매출액":603,
"유동인구":18510,
"여성20대":24.4,
"시간대":"00-06",
"주거인구":2945,
"직장인구":74
},

"건대입구역 6번":{
"점포수":414,
"신생기업생존률":58.44,
"평균영업기간":3.3,
"개업수":14,
"폐업수":15,
"매출액":746,
"유동인구":25331,
"여성20대":12.9,
"시간대":"00-06",
"주거인구":5105,
"직장인구":194
},

"건대입구역":{
"점포수":1800,
"신생기업생존률":46.97,
"평균영업기간":3.4,
"개업수":36,
"폐업수":46,
"매출액":1341,
"유동인구":29805,
"여성20대":22.3,
"시간대":"17-21",
"주거인구":4002,
"직장인구":1689
}
}

# =====================================
# 블록 선택
# =====================================

block_names = [v[0] for v in blocks.values()]

selected_name = st.selectbox(
    "분석할 블록 선택",
    block_names
)

# 선택된 블록 찾기
for key, value in blocks.items():
    if value[0] == selected_name:
        choice = key
        break

if st.button("적합도 분석"):

    b = blocks[choice]

    block_name = b[0]
    area = b[1]

    m = markets[area]

    # =====================================
    # 큰 블록 점수 (50)
    # =====================================

    score_store = (159/m["점포수"])*2

    score_survival = (m["신생기업생존률"]/58.44)*8

    score_period = (m["평균영업기간"]/3.5)*3

    score_open = (m["개업수"]/36)*2

    score_close = (5/m["폐업수"])*3

    score_sales = (m["매출액"]/1341)*8

    score_flow = (m["유동인구"]/29805)*12

    score_gender = (m["여성20대"]/24.4)*4

    score_time = 4 if m["시간대"]=="17-21" else 1

    score_home = (m["주거인구"]/5105)*2

    score_worker = (m["직장인구"]/1689)*2

    big_score = (
        score_store +
        score_survival +
        score_period +
        score_open +
        score_close +
        score_sales +
        score_flow +
        score_gender +
        score_time +
        score_home +
        score_worker
    )

    # =====================================
    # 작은 블록 점수 (50)
    # =====================================

    population = b[2]
    subway = b[3]
    bus = b[4]
    gate = b[5]
    cafe = b[6]
    hospital = b[7]

    score_pop = (population/22470)*20

    score_subway = (170/subway)*7

    score_bus = (bus/6)*5

    score_gate = (398/gate)*5

    if cafe == 0:
        score_cafe = 10
    else:
        score_cafe = (1/cafe)*10

    score_hospital = (hospital/24)*3

    small_score = (
        score_pop +
        score_subway +
        score_bus +
        score_gate +
        score_cafe +
        score_hospital
    )

    total = round(big_score + small_score,1)

    # =====================================
    # 등급
    # =====================================

    if total >= 60:
        grade = "S"

    elif total >= 57:
        grade = "A"

    elif total >= 55:
        grade = "B"

    elif total >= 50:
        grade = "C"

    else:
        grade = "D"

    # =====================================
    # 출력
    # =====================================

    st.header("📊 분석 결과")

    c1,c2,c3 = st.columns(3)

    with c1:
        st.metric("선택 블록", block_name)

    with c2:
        st.metric("최종 적합도", f"{total}점")

    with c3:
        st.metric("등급", grade)

    st.progress(min(total/100,1.0))

    st.subheader("상권 별 분석 가중치 데이터")
    st.write(f"점포수 : {score_store:.2f}")
    st.write(f"신생기업생존률 : {score_survival:.2f}")
    st.write(f"평균영업기간 : {score_period:.2f}")
    st.write(f"개업수 : {score_open:.2f}")
    st.write(f"폐업수 : {score_close:.2f}")
    st.write(f"매출액 : {score_sales:.2f}")
    st.write(f"유동인구/밀도 : {score_flow:.2f}")
    st.write(f"성별·연령별 유동인구 : {score_gender:.2f}")
    st.write(f"시간대별 유동인구 : {score_time:.2f}")
    st.write(f"주거인구 수/밀도 : {score_home:.2f}")
    st.write(f"직장인구 수 : {score_worker:.2f}")

    st.success(f"큰 블록 점수 = {big_score:.2f}점")

    st.subheader("상권 내 구역 별 분석 가중치 데이터")
    st.write(f"유동인구 : {score_pop:.2f}")
    st.write(f"지하철 출구 거리 : {score_subway:.2f}")
    st.write(f"버스정류장 개수 : {score_bus:.2f}")
    st.write(f"건대 정문 거리 : {score_gate:.2f}")
    st.write(f"카페 개수 : {score_cafe:.2f}")
    st.write(f"병원 개수 : {score_hospital:.2f}")

    st.success(f"작은 블록 점수 = {small_score:.2f}점")

    st.subheader("종합 의견")

    if total >= 80:
        st.success("카페 창업 추천 지역입니다.")

    elif total >= 70:
        st.info("창업 가능성이 높은 지역입니다.")

    elif total >= 60:
        st.warning("신중한 검토가 필요합니다.")

    else:
        st.error("카페 창업 적합도가 낮습니다.")
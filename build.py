#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds index.html for the Japanese city comparison page from the data below."""
import html
import json
import os
from PIL import Image

IMG_DIR = "assets/images"

REGIONS = [
    dict(
        id="nagoya", num="①", emoji="❄️", name="나고야 + 시라카와고",
        tagline="눈 구경과 신나는 체험", headline="눈의 나라로 떠나는 여행!",
        desc="나고야는 일본의 큰 도시이고, 조금 멀리 가면 동화책에서 나올 것 같은 하얀 눈 마을 시라카와고가 있어요.",
        gallery=[("04", "눈이 소복이 쌓인 시라카와고 마을"), ("05", "레고랜드에서 노는 아이들"), ("06", "신칸센과 자기부상열차가 있는 철도 박물관")],
        acts=[
            ("07", "시라카와고 눈 마을 구경", "지붕에 눈이 소복소복 쌓인 옛날 집들을 구경해요. 정말 동화 속 마을 같아요!"),
            ("08", "레고랜드", "레고로 만든 멋진 건물과 자동차를 보고 놀이기구도 타요!"),
            ("09", "신칸센 철도 박물관", "진짜 신칸센과 자기부상열차를 구경하고 기차 운전 체험도 해요."),
            ("10", "나고야 수족관", "돌고래와 바다 생물들을 만나봐요."),
        ],
        food_title="🍤 나고야에서 먹어볼 음식",
        foods=[("11", "히츠마부시", "맛있는 장어 덮밥"), ("12", "미소카츠", "진한 된장 소스 돈가스"),
               ("13", "테바사키", "바삭하고 맛있는 닭날개"), ("14", "기시멘", "넓적하고 쫄깃한 국수")],
        recommend="눈사람을 만들고 싶고, 레고와 기차, 놀이기구도 좋아하는 어린이!",
        note="렌터카 없이 여행하는 일정이에요. 시라카와고는 나고야에서 직행 고속버스나 일일 버스투어로 다녀오는 편이 편해요(편도 약 3시간). 레고랜드·철도박물관·수족관은 전철과 버스로 갈 수 있어요.",
        vote_label="나고야 + 시라카와고", vote_sub="눈 마을과 레고랜드",
        vote_img="04", map_q="Nagoya+Station+Japan", color="#3b82f6", color2="#1d4ed8",
    ),
    dict(
        id="shizuoka", num="②", emoji="🗻", name="시즈오카 + 후지노미야 + 후지산",
        tagline="커다란 산과 폭포, 신기한 동물", headline="🗻 후지산과 신비로운 폭포를 찾아서!",
        desc="일본에서 가장 유명한 산인 후지산이 있는 지역이에요. 후지노미야에서는 하얀 실처럼 흘러내리는 폭포와 후지산을 지키는 신사, 사파리파크까지 함께 만날 수 있어요. 하얀 눈을 쓴 후지산을 아주 가까이에서 볼 수 있어요.",
        gallery=[("15", "호수 너머로 보이는 후지산"), ("16", "후지 사파리파크의 기린"), ("57", "후지노미야 시내에서 바라본 후지산")],
        acts=[
            ("50", "시라이토 폭포", "후지산의 지하수가 흘러나와 만들어진 아름다운 폭포예요. 폭포가 하얀 실처럼 여러 갈래로 흘러내려요."),
            ("51", "후지산 혼구 센겐타이샤", "후지산을 지키는 신을 모시는 신사예요. 맑은 샘물과 예쁜 연못도 볼 수 있어요."),
            ("52", "후지산 세계유산센터", "후지산에 대해 재미있게 배울 수 있는 곳이에요. 건물도 독특하게 생겼어요."),
            ("53", "후지 사파리파크", "사파리 버스를 타고 사자와 기린을 가까이에서 만나요!"),
            ("54", "다누키호수", "호수에 비친 후지산을 구경하고 아름다운 자연 속에서 산책해요."),
        ],
        food_title="🍜 시즈오카·후지노미야에서 먹어볼 음식", foods_cols=3,
        foods=[("22", "시즈오카 오뎅", "꼬치에 꽂은 따뜻한 어묵"), ("55", "후지노미야 야키소바", "쫄깃한 면으로 만든 지역 명물 볶음면"),
               ("23", "사쿠라에비 튀김", "벚꽃처럼 예쁜 작은 새우 튀김"), ("24", "장어덮밥", "달콤한 소스의 장어와 밥"),
               ("56", "아사기리 고원 아이스크림", "후지산 기슭의 우유로 만든 부드러운 아이스크림"), ("25", "녹차 아이스크림", "향긋하고 달콤한 녹차 디저트")],
        recommend="큰 산과 동물을 좋아하고, 예쁜 폭포와 자연 속에서 사진을 많이 찍고 싶은 어린이!",
        note="추천 5일 동선은 1일차 시즈오카 시내 → 2일차 니혼다이라 및 후지산 전망 → 3일차 후지노미야·시라이토 폭포·세계유산센터 → 4일차 후지 사파리파크·다누키호수 → 5일차 여유 관광 및 귀국 준비예요. 2월에는 후지산 5합목 등산로와 고지대 도로가 통제될 수 있으니 무리하게 높은 곳까지 오르는 일정은 빼는 편이 좋아요.",
        vote_label="시즈오카 + 후지노미야 + 후지산", vote_sub="후지산과 신비로운 폭포",
        vote_img="50", map_q="Mount+Fuji+Japan", color="#8b5cf6", color2="#5b21b6",
    ),
    dict(
        id="hakodate", num="③", emoji="🐒", name="하코다테 + 아오모리 근교",
        tagline="눈과 동물, 신기한 바다 체험", headline="눈 속에서 원숭이를 만나요!",
        desc="일본 북쪽 홋카이도에 있는 눈이 많이 오는 도시예요. 하얀 눈과 예쁜 야경, 맛있는 해산물이 유명해요. 신칸센을 타고 아오모리까지 가볼 수도 있어요.",
        gallery=[("26", "겨울밤 하코다테 시내의 불빛"), ("27", "눈에 덮인 별 모양 고료카쿠"), ("28", "아오모리 네부타 축제 인형")],
        acts=[
            ("29", "온천에 들어간 원숭이", "추운 겨울에 따뜻한 온천물에 몸을 담근 원숭이들을 구경해요!"),
            ("30", "별 모양 성 구경", "위에서 내려다보면 커다란 별 모양인 고료카쿠를 볼 수 있어요."),
            ("31", "오징어 낚시", "시장에서 살아 있는 오징어를 직접 낚아보는 특별한 체험!"),
            ("32", "아오모리 네부타 박물관", "아주 크고 화려한 일본 축제 인형을 구경해요."),
            ("33", "오누마 국정공원", "하얀 눈이 쌓인 호수와 산을 구경해요."),
        ],
        food_title="🍣 하코다테에서 먹어볼 음식",
        foods=[("34", "해산물 덮밥", "연어알과 게살이 가득!"), ("35", "시오라멘", "맑고 담백한 국물 라면"),
               ("36", "럭키삐에로 버거", "하코다테에서 유명한 햄버거"), ("37", "이카메시", "오징어 속에 밥을 넣은 음식")],
        recommend="눈을 좋아하고 원숭이, 오징어 낚시, 신기한 축제 구경을 하고 싶은 어린이!",
        note="노보리베츠는 일정에서 제외했어요. 아오모리까지 신칸센 이동을 넣으면 이동일이 추가되므로 5~6일 일정에서는 하코다테와 오누마를 중심으로 하고 아오모리를 선택적으로 넣는 편이 좋아요.",
        vote_label="하코다테", vote_sub="눈과 온천 원숭이",
        vote_img="26", map_q="Hakodate+Japan", color="#0ea5e9", color2="#075985",
    ),
    dict(
        id="kitakyushu", num="④", emoji="🐧", name="기타큐슈 + 시모노세키",
        tagline="배 타기와 수족관, 맛있는 음식", headline="배를 타고 바다 건너 모험을 떠나요!",
        desc="일본의 남쪽에 있는 항구 도시예요. 작은 배를 타고 바다를 건너 다른 도시로 갈 수도 있고, 수족관에서 펭귄도 만날 수 있어요!",
        gallery=[("38", "모지코 레트로의 옛 항구 풍경"), ("39", "수족관 안의 커다란 수조"), ("40", "시장에 진열된 신선한 해산물")],
        acts=[
            ("41", "작은 배 타기", "기타큐슈에서 시모노세키까지 배를 타고 바다를 건너요. 약 5분이면 도착!"),
            ("42", "가이쿄칸 수족관", "귀여운 펭귄과 다양한 바다 동물들을 만나봐요."),
            ("43", "모지코 레트로", "옛날 유럽에 온 것 같은 예쁜 항구 거리를 산책해요."),
            ("44", "쓰노시마대교", "에메랄드빛 바다 위에 길게 놓인 다리를 구경해요. 자동차 여행으로 가면 좋아요."),
            ("45", "가라토시장", "여러 가지 초밥과 맛있는 해산물을 골라 먹어요."),
        ],
        food_title="🍛 기타큐슈와 시모노세키에서 먹어볼 음식",
        foods=[("46", "야키카레", "치즈와 계란을 올려 구운 카레"), ("47", "복어 요리", "시모노세키의 유명한 음식"),
               ("48", "가와라소바", "뜨거운 기와 위에 올린 메밀국수"), ("49", "모둠 초밥", "신선한 생선으로 만든 초밥")],
        recommend="배 타는 것을 좋아하고, 수족관과 펭귄을 보고 싶고, 맛있는 초밥도 먹고 싶은 어린이!",
        note="가라토시장과 모지코 사이에는 약 5분짜리 페리가 있어요. 모지코 레트로·가라토시장·가이쿄칸 수족관·고쿠라성은 JR과 시내버스로 모두 갈 수 있지만, 쓰노시마대교는 대중교통만으로 왕복하기 어려워 이번 여행에서는 빼는 편이 좋아요. 페리 운항 시간과 가라토시장 영업일을 미리 확인하세요.",
        vote_label="기타큐슈", vote_sub="배와 펭귄 수족관",
        vote_img="38", map_q="Mojiko+Retro+Kitakyushu+Japan", color="#14b8a6", color2="#0f766e",
    ),
    dict(
        id="beppu", num="⑤", emoji="🦁", name="벳푸 + 유후인 + 아프리칸 사파리",
        tagline="동물 사파리와 신기한 온천", headline="🦁 동물 사파리와 신기한 온천 여행!",
        desc="일본에서도 온천으로 아주 유명한 곳이에요. 땅에서 뜨거운 수증기가 올라오고 신기한 색깔의 온천도 있어요. 조금 이동하면 사자와 기린에게 먹이를 주는 사파리도 있고, 동화 같은 마을 유후인도 만날 수 있어요.",
        gallery=[("60", "김이 올라오는 벳푸 지옥온천의 하늘색 연못"), ("62", "돌고래가 뛰노는 우미타마고 수족관"), ("90", "유후인의 고요한 긴린코 호수")],
        acts=[
            ("61", "규슈 자연동물공원 아프리칸 사파리", "사파리 버스를 타고 사자, 코끼리, 기린에게 먹이를 주는 체험을 해요!"),
            ("63", "벳푸 지옥온천", "파란색, 빨간색 등 신기한 색깔의 뜨거운 온천을 구경해요."),
            ("64", "우미타마고 수족관", "돌고래와 바다 동물들을 만나요."),
            ("65", "유후인 플로럴 빌리지", "동화 속 작은 마을 같은 예쁜 상점들을 구경해요."),
        ],
        food_title="🍡 벳푸와 유후인에서 먹어볼 음식",
        foods=[("66", "토리텐", "바삭한 닭고기 튀김"), ("67", "지고쿠무시", "온천 증기로 쪄낸 음식"),
               ("68", "당고지루", "넓적한 면 같은 경단이 들어간 국물"), ("69", "유후인 롤케이크", "부드럽고 달콤한 디저트")],
        recommend="동물에게 먹이를 주고, 신기한 색깔 온천도 구경하고, 맛있는 디저트도 먹고 싶은 어린이!",
        note="추천 일정은 벳푸 3박 + 유후인 2박이에요. 아프리칸 사파리는 벳푸역에서 버스로 약 50분, 우미타마고 수족관과 지옥온천은 시내버스, 유후인은 벳푸에서 직행버스로 약 50분 걸려요. 렌터카 없이도 다닐 수 있지만 유후인행 버스 시간표를 미리 확인해 두는 게 좋아요.",
        vote_label="벳푸 + 유후인", vote_sub="동물과 온천",
        vote_img="61", map_q="Beppu+Onsen+Japan", color="#f97316", color2="#c2410c",
    ),
    dict(
        id="tottori", num="⑥", emoji="🏜️", name="돗토리 + 요나고 + 마쓰에",
        tagline="모래언덕과 코난, 만화 여행", headline="🏜️ 일본에서 사막을 만나고 요괴를 찾아요!",
        desc="일본에 사막처럼 넓은 모래언덕이 있다는 사실 알고 있나요? 모래언덕에서 놀고, 만화 속 요괴와 명탐정 코난도 만날 수 있는 곳이에요. 조금 더 가면 호수 위에 떠 있는 마쓰에성도 있어요.",
        gallery=[("70", "낙타와 함께 걷는 돗토리 사구"), ("71", "길을 따라 서 있는 요괴 동상"), ("72", "눈을 쓰고 있는 마쓰에성")],
        acts=[
            ("73", "돗토리 사구", "엄청나게 큰 모래언덕을 걸으며 낙타도 만날 수 있어요. 모래 썰매도 즐길 수 있어요."),
            ("74", "미즈키 시게루 로드", "일본 만화에 나오는 신기한 요괴 동상들을 찾아봐요!"),
            ("75", "코난 마을", "명탐정 코난의 작가가 태어난 마을이에요. 코난 캐릭터와 기념사진을 찍어요."),
            ("76", "마쓰에성", "일본의 옛날 성과 호수를 구경해요."),
        ],
        food_title="🍜 돗토리와 마쓰에에서 먹어볼 음식",
        foods=[("77", "규코쓰 라멘", "소뼈로 우려낸 라멘"), ("78", "마쓰바게", "겨울철 유명한 대게"),
               ("79", "이즈모 소바", "향이 진한 메밀국수"), ("80", "돗토리 배 디저트", "달콤하고 아삭한 배")],
        recommend="모래언덕에서 신나게 뛰어놀고, 만화 캐릭터를 찾아다니는 걸 좋아하는 어린이!",
        note="추천 일정은 요나고 3박 + 돗토리 1박 + 마쓰에 1박이에요. 돗토리 사구는 돗토리역에서 버스로 약 20분, 코난 마을은 JR 유라역, 요괴 거리는 사카이미나토역에서 걸어서 갈 수 있어요. 다만 도시 사이가 멀어 기차 이동 시간이 길고, 숙소를 한 곳에만 잡으면 오가는 시간이 늘어나요.",
        vote_label="돗토리 + 요나고 + 마쓰에", vote_sub="모래언덕과 코난",
        vote_img="70", map_q="Tottori+Sand+Dunes+Japan", color="#ca8a04", color2="#854d0e",
    ),
    dict(
        id="hiroshima", num="⑦", emoji="🦌", name="히로시마 + 미야지마",
        tagline="사슴과 바다 위의 신사", headline="🦌 사슴과 바다 위의 신비한 문을 찾아서!",
        desc="바다 위에 커다란 빨간 문이 떠 있는 것처럼 보이는 섬이 있어요. 섬에는 사슴들도 자유롭게 돌아다녀요. 배를 타고 섬에 가서 사슴도 만나고 커다란 도리이도 구경해요.",
        gallery=[("81", "바다 위에 서 있는 미야지마의 빨간 문"), ("82", "빨간 문 앞에 서 있는 사슴"), ("83", "숲 위로 지나가는 미야지마 로프웨이")],
        acts=[
            ("84", "미야지마 사슴", "섬 곳곳을 돌아다니는 사슴들을 만나요."),
            ("85", "바다 위의 빨간 문", "바닷물 위에 서 있는 신기한 신사를 구경해요."),
            ("86", "미야지마 로프웨이", "케이블카를 타고 높은 산으로 올라가요."),
            ("87", "마쓰다 자동차 박물관", "자동차가 만들어지는 과정과 다양한 자동차를 구경해요. 사전 예약이 필요할 수 있어요."),
        ],
        food_title="🍴 히로시마에서 먹어볼 음식", foods_cols=2,
        foods=[("88", "히로시마 오코노미야키", "면과 양배추가 들어간 부침 요리"), ("89", "모미지 만주", "단풍잎 모양의 달콤한 빵")],
        recommend="사슴과 동물을 좋아하고, 배를 타고 섬에 가보고 싶은 어린이!",
        note="추천 일정은 히로시마 3박 + 미야지마 1박 + 히로시마 1박이에요. 히로시마 시내는 노면전차, 미야지마는 JR 열차와 페리로 1시간 안에 갈 수 있어 렌터카 없이 가장 다니기 편한 곳이에요. 마쓰다 박물관은 미리 예약해야 할 수 있어요.",
        vote_label="히로시마 + 미야지마", vote_sub="사슴과 바다 위 신사",
        vote_img="81", map_q="Itsukushima+Shrine+Miyajima+Japan", color="#e11d48", color2="#9f1239",
    ),
]

REASONS = [
    ("snow", "❄️", "눈 구경과 재미있는 체험!"),
    ("animal", "🐾", "동물과 자연이 좋아요!"),
    ("food", "🍜", "맛있는 음식을 많이 먹고 싶어요!"),
    ("ride", "🚄", "기차, 배, 놀이기구가 좋아요!"),
]

OFFICIAL = [
    ("나고야 공식 관광 안내", "https://www.nagoya-info.jp/en/feature/detail/64/", "레고랜드·철도박물관·수족관 등 아이와 함께하는 나고야 여행 정보"),
    ("시즈오카 공식 관광 안내", "https://www.visit-shizuoka.com/en/", "후지산과 시즈오카 지역 관광 정보 (영문 공식 사이트)"),
    ("하코다테 어린이 추천 관광지", "https://www.hakodate.travel/en/more-about-hakodate/children/", "하코다테 공식 관광 사이트의 아이 동반 추천 코스"),
    ("기타큐슈 공식 관광 안내", "https://kitakyushucity.guide/en/", "모지코 레트로·가라토시장 등 기타큐슈 공식 관광 안내"),
    ("벳푸·유후인 관광 안내", "https://www.visit-oita.jp/", "벳푸 지옥온천·유후인·아프리칸 사파리 등 오이타현 관광 정보"),
    ("돗토리 사구·관광 안내", "https://www.torican.jp/", "돗토리 사구·요괴 로드·코난 마을 등 돗토리시 공식 관광 안내"),
    ("히로시마·미야지마 관광 안내", "https://visithiroshima.net/", "미야지마·이쓰쿠시마 신사·히로시마 시내 공식 관광 안내"),
]

COMPARE = [
    ("①", "❄️", "나고야 + 시라카와고", "눈 마을 + 도시형 체험",
     "눈사람, 레고랜드, 기차(철도박물관), 수족관", "좋음",
     "시라카와고는 나고야 출발 버스투어(왕복 일일투어) 추천 — 편도 약 3시간."),
    ("②", "🗻", "시즈오카 + 후지노미야 + 후지산", "후지산 절경 + 폭포·신사·사파리",
     "시라이토 폭포, 혼구 센겐타이샤, 후지 사파리파크, 다누키호수", "보통",
     "외곽 관광지 버스가 2시간 간격인 시간대가 있어요. 2월에는 5합목 등산로·고지대 도로가 통제될 수 있어요."),
    ("③", "🐒", "하코다테 + 아오모리 근교", "눈 + 야경 + 해산물 + 원숭이 온천",
     "온천 원숭이, 오징어 낚시, 별 모양 성, 네부타 박물관", "좋음",
     "눈길과 추위 대비(방한·미끄럼 방지 신발). 아오모리까지 넣으면 이동일이 하루 늘어나 선택으로 두는 편이 좋아요."),
    ("④", "🐧", "기타큐슈 + 시모노세키", "배·수족관·항구 산책",
     "5분 배 타기, 펭귄 수족관, 시장 초밥", "매우 좋음",
     "페리 운항 시간과 가라토시장 영업일 확인. 쓰노시마대교는 대중교통으로 어려워 제외."),
    ("⑤", "🦁", "벳푸 + 유후인 + 아프리칸 사파리", "동물 사파리 + 온천 + 동화 마을",
     "사파리 먹이 주기, 지옥온천, 돌고래 수족관, 유후인 거리", "좋음",
     "유후인행 버스 시간표 확인. 아프리칸 사파리는 벳푸역에서 버스로 약 50분."),
    ("⑥", "🏜️", "돗토리 + 요나고 + 마쓰에", "모래언덕 + 코난 + 요괴",
     "사구 낙타, 요괴 거리, 코난 마을, 마쓰에성", "보통",
     "지역 간 이동시간이 길어 숙소를 나눠 잡기(요나고 3박 + 돗토리 1박 + 마쓰에 1박)."),
    ("⑦", "🦌", "히로시마 + 미야지마", "사슴 + 바다 위 신사 + 섬",
     "섬 사슴, 이쓰쿠시마 신사, 로프웨이, 마쓰다 박물관", "매우 좋음",
     "미야지마는 JR + 페리로 약 1시간. 마쓰다 박물관은 사전 예약."),
]

LOCATIONS = [
    ("❄️", "나고야", "35.1815, 136.9066", "Nagoya+Station+Japan"),
    ("❄️", "시라카와고", "36.2578, 136.9063", "Shirakawa-go+Japan"),
    ("🗻", "시즈오카·후지노미야", "35.2221, 138.6215", "Fujinomiya+Japan"),
    ("🐒", "하코다테", "41.7687, 140.7288", "Hakodate+Japan"),
    ("🐧", "기타큐슈·시모노세키", "33.9578, 130.9415", "Shimonoseki+Japan"),
    ("🦁", "벳푸·유후인", "33.2794, 131.5000", "Beppu+Onsen+Japan"),
    ("🏜️", "돗토리 사구", "35.5396, 134.2280", "Tottori+Sand+Dunes+Japan"),
    ("🏜️", "요나고·마쓰에", "35.4723, 133.0505", "Matsue+Castle+Japan"),
    ("🦌", "히로시마·미야지마", "34.2959, 132.3198", "Itsukushima+Shrine+Miyajima+Japan"),
]


def dims(code):
    with Image.open(os.path.join(IMG_DIR, code + ".jpg")) as im:
        return im.size


def media(code, alt, sizes, cls="", emoji=""):
    w, h = dims(code)
    e = html.escape(alt, quote=True)
    return (
        f'<img class="{cls}" src="./{IMG_DIR}/{code}.jpg" '
        f'srcset="./{IMG_DIR}/{code}-s.jpg 420w, ./{IMG_DIR}/{code}.jpg {w}w" '
        f'sizes="{sizes}" width="{w}" height="{h}" alt="{e}" loading="lazy" decoding="async" '
        f'onerror="this.style.display=\'none\'">'
    )


CSS = """
:root{
  --bg:#f5f7fb; --card:#ffffff; --ink:#101828; --ink2:#475467; --line:#e4e9f2;
  --brand:#1e3a8a; --accent:#f59e0b; --radius:18px; --shadow:0 2px 10px rgba(16,24,40,.06),0 12px 28px rgba(16,24,40,.06);
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Malgun Gothic","Noto Sans KR",system-ui,"Segoe UI",Roboto,sans-serif;
  font-size:17px;line-height:1.65;word-break:keep-all;overflow-wrap:anywhere}
img{max-width:100%;height:auto;display:block}
a{color:#1d4ed8}
h1,h2,h3,h4,h5{margin:0;line-height:1.3;letter-spacing:-.01em}
p{margin:0}
.wrap{width:min(1080px,100% - 32px);margin-inline:auto}
.skip{position:absolute;left:-9999px}
.skip:focus{left:8px;top:8px;z-index:99;background:#fff;padding:8px 12px;border-radius:8px}

/* ---------- hero ---------- */
.hero{position:relative;color:#fff;overflow:hidden;
  background:radial-gradient(1200px 500px at 15% -10%,#1e40af 0%,#0b1736 55%,#061024 100%)}
.hero::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(700px 260px at 85% 0%,rgba(56,189,248,.28),transparent 70%)}
.hero-inner{position:relative;padding:34px 0 30px;text-align:center}
.kicker{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;
  color:#bfdbfe;border:1px solid rgba(191,219,254,.4);border-radius:999px;padding:5px 12px;margin-bottom:14px}
.hero h1{font-size:clamp(24px,5.4vw,40px);font-weight:800;text-shadow:0 2px 16px rgba(0,0,0,.35)}
.hero-sub{font-size:clamp(16px,3.6vw,22px);font-weight:700;color:#fde68a;margin-top:10px}
.hero-lead{margin:14px auto 0;max-width:660px;color:#dbe6f7;font-size:15.5px}
.hero-pics{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:24px auto 0;max-width:980px}
.hero-pics figure{margin:0;border-radius:14px;overflow:hidden;background:#132449;box-shadow:0 8px 24px rgba(0,0,0,.3)}
.hero-pics img{width:100%;aspect-ratio:4/3;object-fit:cover}
.quick{position:relative;display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:22px}
.quick a{display:inline-flex;align-items:center;gap:6px;text-decoration:none;color:#0b1736;
  background:#fff;border-radius:999px;padding:9px 15px;font-size:14.5px;font-weight:700;box-shadow:0 6px 16px rgba(0,0,0,.18)}
.quick a:active{transform:translateY(1px)}
.quick a.vote{background:#fde68a}

/* ---------- sections ---------- */
main{padding:10px 0 60px}
.region{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  box-shadow:var(--shadow);padding:20px;margin-top:22px;scroll-margin-top:64px;
  border-top:5px solid var(--c,var(--brand))}
.region-head{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.num{display:grid;place-items:center;width:40px;height:40px;border-radius:12px;flex:0 0 auto;
  background:color-mix(in srgb,var(--c,#1e3a8a) 14%,#fff);color:var(--c,#1e3a8a);font-size:20px;font-weight:800}
.region-head h2{font-size:clamp(19px,4vw,25px)}
.tagline{color:var(--ink2);font-size:14.5px;font-weight:600}
.maplink{margin-left:auto;font-size:13.5px;font-weight:700;text-decoration:none;color:var(--ink2);
  border:1px solid var(--line);border-radius:999px;padding:6px 12px;background:#fafbfe}
.headline{font-size:clamp(18px,3.8vw,23px);margin-top:16px;color:var(--c,var(--brand))}
.intro{margin-top:12px;background:#f8fafc;border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.intro h4{font-size:14px;color:var(--ink2);font-weight:800;letter-spacing:.02em;margin-bottom:6px}
.intro p{font-size:16.5px}
.gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:14px}
.gallery figure{margin:0;position:relative;border-radius:12px;overflow:hidden;background:#eef2f8}
.gallery img{width:100%;aspect-ratio:1/1;object-fit:cover}
.block-title{font-size:16px;font-weight:800;margin-top:24px;display:flex;align-items:center;gap:8px}
.block-title::before{content:"";width:4px;height:18px;border-radius:2px;background:var(--c,var(--brand))}
.acts{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin-top:12px}
.act{margin:0;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.act figure{margin:0;background:#eef2f8}
.act img{width:100%;aspect-ratio:4/3;object-fit:cover}
.act-body{padding:11px 13px 14px;display:flex;gap:9px;align-items:flex-start}
.step{flex:0 0 auto;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;
  background:var(--c,var(--brand));color:#fff;font-size:13px;font-weight:800;margin-top:2px}
.act h5{font-size:16px}
.act p{font-size:14.5px;color:var(--ink2);margin-top:3px}
.foods{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:12px}
.foods.threeup{grid-template-columns:repeat(3,1fr)}
.foods.twoup{grid-template-columns:repeat(2,1fr);max-width:640px}
.food{margin:0;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#fff}
.food figure{margin:0;background:#eef2f8}
.food img{width:100%;aspect-ratio:1/1;object-fit:cover}
.food .fb{padding:9px 11px 12px}
.food h5{font-size:15.5px}
.food p{font-size:13.5px;color:var(--ink2);margin-top:2px}
.twocol{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:20px}
.rec,.note{border-radius:14px;padding:14px 16px}
.rec{background:color-mix(in srgb,var(--c,#1e3a8a) 8%,#fff);border:1px solid color-mix(in srgb,var(--c,#1e3a8a) 22%,#fff)}
.note{background:#fffbeb;border:1px dashed #f0c46a}
.rec h5,.note h5{font-size:14.5px;font-weight:800;margin-bottom:5px}
.note h5{color:#92400e}
.rec p,.note p{font-size:15px}

/* ---------- vote ---------- */
.vote{background:linear-gradient(160deg,#0b1736,#1e3a8a 60%,#2563eb);color:#fff;
  border-radius:22px;padding:26px 20px;margin-top:28px;box-shadow:var(--shadow);scroll-margin-top:64px}
.vote h2{font-size:clamp(21px,4.4vw,28px);text-align:center}
.vote .vlead{text-align:center;color:#dbe6f7;margin-top:8px;font-size:15.5px}
.vstep{margin-top:22px;background:rgba(255,255,255,.98);color:var(--ink);border-radius:16px;padding:16px}
.vstep h3{font-size:16px;font-weight:800;display:flex;align-items:center;gap:8px}
.vstep h3 .cnt{margin-left:auto;font-size:13px;font-weight:800;color:#1e3a8a;background:#eaf1ff;border-radius:999px;padding:3px 10px}
.vstep h3 span.n{display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--brand);color:#fff;font-size:13px}
.opts{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:12px}
.opt{position:relative;display:flex;cursor:pointer}
.opt input{position:absolute;opacity:0;width:1px;height:1px}
.opt .box{border:2px solid var(--line);border-radius:14px;overflow:hidden;background:#fff;transition:.15s;height:100%;flex:1;display:flex;flex-direction:column;min-width:0}
.opt img{width:100%;aspect-ratio:16/10;object-fit:cover;background:#eef2f8}
.opt .lb{padding:8px 10px 11px;font-size:14.5px;font-weight:700;line-height:1.35;flex:1}
.opt .lb small{display:block;font-size:12.5px;color:var(--ink2);font-weight:600;margin-top:2px}
.opt input:checked + .box{border-color:#f59e0b;box-shadow:0 0 0 3px rgba(245,158,11,.25)}
.opt input:focus-visible + .box{outline:3px solid #2563eb;outline-offset:2px}
.chips{display:flex;flex-wrap:wrap;gap:9px;margin-top:12px}
.chip{position:relative;cursor:pointer}
.chip input{position:absolute;opacity:0;width:1px;height:1px}
.chip span{display:inline-block;border:2px solid var(--line);border-radius:999px;padding:8px 14px;font-size:14.5px;font-weight:700;background:#fff;transition:.15s}
.chip input:checked + span{border-color:#f59e0b;background:#fff7e6}
.chip input:focus-visible + span{outline:3px solid #2563eb;outline-offset:2px}
.picked{margin-top:16px;border-radius:14px;padding:14px 16px;background:#fff;color:var(--ink);border:1px solid var(--line)}
.picked .plabel{font-size:13px;font-weight:800;color:var(--ink2);letter-spacing:.02em}
.picked .pname{font-size:19px;font-weight:800;margin-top:2px}
.picked .preason{font-size:14.5px;color:var(--ink2);margin-top:2px}
.done{display:block;width:100%;margin-top:16px;border:0;border-radius:14px;padding:15px;
  font-size:17.5px;font-weight:800;color:#3f2d00;background:linear-gradient(180deg,#fde68a,#f6c744);
  box-shadow:0 10px 22px rgba(0,0,0,.25);cursor:pointer;font-family:inherit}
.done:disabled{background:linear-gradient(180deg,#e9edf5,#dde3ee);color:#8a94a6;cursor:not-allowed;box-shadow:none}
.hint{font-size:13.5px;color:#93a3bd;text-align:center;margin-top:8px}
.result{margin-top:16px;border-radius:16px;padding:20px;text-align:center;color:var(--ink);
  background:linear-gradient(180deg,#fffdf5,#fff6dd);border:2px solid #f6c744;display:none}
.result.show{display:block;animation:pop .35s ease-out}
@keyframes pop{from{transform:scale(.96);opacity:0}to{transform:scale(1);opacity:1}}
.result .r1{font-size:14px;font-weight:800;color:#92400e;letter-spacing:.04em}
.result .r2{font-size:clamp(21px,4.6vw,27px);font-weight:900;margin-top:6px}
.result .r3{font-size:15px;color:#5b4416;margin-top:6px}
.result .r4{font-size:13px;color:#8a7a55;margin-top:12px}
.result .emoji{font-size:34px;line-height:1}
.reset{margin-top:12px;background:none;border:1px solid #f0c46a;color:#92400e;border-radius:999px;
  padding:7px 15px;font-size:14px;font-weight:700;cursor:pointer;font-family:inherit}
/* ---------- tally ---------- */
.tally{margin-top:18px;background:#fff;color:var(--ink);border-radius:16px;padding:16px}
.tally-head{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.tally-head h3{font-size:16px;font-weight:800}
.tally-sum{margin-left:auto;font-size:12.5px;font-weight:800;color:#1e3a8a;background:#eaf1ff;
  border-radius:999px;padding:4px 11px;white-space:nowrap;font-variant-numeric:tabular-nums}
.tally-list{list-style:none;margin:13px 0 0;padding:0;display:grid;gap:10px}
.trow{display:grid;grid-template-columns:1fr auto;column-gap:10px;row-gap:5px;align-items:center}
.trow .tl{display:flex;align-items:center;gap:6px;min-width:0;font-size:14.5px;font-weight:700}
.trow .tr{flex:0 0 auto;width:20px;text-align:center;font-size:13px;line-height:1}
.trow .nm{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.trow .tc{font-size:14px;font-weight:800;color:#1e3a8a;font-variant-numeric:tabular-nums}
.trow.lead .tc{color:#b45309}
.trow.lead .nm{color:#b45309}
.tbar{grid-column:1/-1;height:8px;background:#e8eefa;border-radius:999px;overflow:hidden}
.tbar > i{display:block;height:100%;width:0;background:#2563eb;border-radius:999px;
  transition:width .45s ease;min-width:0}
.tally-note{margin-top:12px;font-size:12.5px;color:var(--ink2);text-align:center;line-height:1.5}
.tally-foot{margin-top:12px;display:flex;justify-content:center}
.tally-reset{background:#fff;border:1px solid #f0c46a;color:#92400e;border-radius:999px;
  padding:8px 16px;font-size:14px;font-weight:800;cursor:pointer;font-family:inherit;transition:.15s}
.tally-reset:hover{background:#fff7e6}
.tally-reset:focus-visible{outline:3px solid #2563eb;outline-offset:2px}

/* ---------- parents ---------- */
.parents{margin-top:34px}
.parents>h2{font-size:clamp(20px,4.2vw,26px)}
.parents>.sub{color:var(--ink2);margin-top:6px;font-size:15px}
.tablewrap{margin-top:14px;border:1px solid var(--line);border-radius:16px;overflow:hidden;background:#fff;box-shadow:var(--shadow)}
table{width:100%;border-collapse:collapse;font-size:15px}
th,td{padding:12px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
thead th{background:#eff4fc;font-size:13.5px;color:#1e3a8a;font-weight:800;letter-spacing:.02em;white-space:nowrap}
tbody tr:last-child td{border-bottom:0}
td .tname{font-weight:800;font-size:15.5px;display:flex;gap:7px;align-items:center}
td.cnum{width:44px;white-space:nowrap}
td.cname{min-width:168px}
td .t1{color:var(--ink2);font-size:14px}
.pill{display:inline-block;border-radius:999px;padding:2px 9px;font-size:12.5px;font-weight:800;white-space:nowrap}
.pill.p3{background:#dcfce7;color:#166534}
.pill.p2{background:#fef3c7;color:#92400e}
.pill.p1{background:#e2e8f0;color:#334155}
.links{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin-top:18px}
.linkcard{display:flex;flex-direction:column;gap:4px;text-decoration:none;color:inherit;
  border:1px solid var(--line);border-radius:16px;padding:15px 16px;background:#fff;box-shadow:var(--shadow)}
.linkcard:hover{border-color:#bfdbfe}
.linkcard .lt{font-weight:800;font-size:15.5px;color:#1d4ed8}
.linkcard .ld{font-size:13.5px;color:var(--ink2)}
.linkcard .lu{font-size:12px;color:#98a2b3;word-break:break-all}
.where{margin-top:20px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px;box-shadow:var(--shadow)}
.where h3{font-size:16px;font-weight:800}
.where p.s{font-size:14px;color:var(--ink2);margin-top:4px}
.locs{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px;margin-top:12px}
.loc{border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:#fafbff}
.loc .ln{font-weight:700;font-size:14.5px}
.loc .lc{font-size:12.5px;color:var(--ink2);font-variant-numeric:tabular-nums}
.loc a{font-size:12.5px;font-weight:700}
.tipcard{margin-top:18px;background:#eff6ff;border:1px solid #bfdbfe;border-radius:16px;padding:16px}
.tipcard h3{font-size:16px;font-weight:800;color:#1e3a8a}
.tipcard p{font-size:15px;margin-top:6px}
.tipcard p+p{margin-top:6px}
footer{padding:26px 0 48px;color:#667085;font-size:13px;text-align:center}
footer p+p{margin-top:4px}
footer a{color:#475467}

@media (max-width:640px){
  body{font-size:16.5px}
  .wrap{width:calc(100% - 24px)}
  .region{padding:16px}
  .twocol{grid-template-columns:1fr}
  .gallery{grid-template-columns:repeat(3,1fr);gap:6px}
  .acts{grid-template-columns:1fr 1fr;gap:9px}
  .act h5{font-size:14.5px}
  .act p{font-size:13px}
  .act-body{padding:9px 10px 11px;gap:6px;flex-direction:column}
  .step{width:20px;height:20px;font-size:12px;margin:0}
  .foods{grid-template-columns:1fr 1fr;gap:8px}
  .foods.threeup{grid-template-columns:1fr 1fr}
  .foods.twoup{grid-template-columns:1fr 1fr}
  .food h5{font-size:14px}
  .food p{font-size:12.5px}
  .opts{grid-template-columns:1fr 1fr}
  .opt .lb{font-size:13.5px}
  .tally{padding:14px}
  .tally-head h3{font-size:15px}
  .tally-sum{margin-left:0;width:100%;text-align:center}
  .trow .tl{font-size:13.5px}
  .tally-note{font-size:12px}
  .hero-inner{padding:26px 0 24px}
  .hero-pics{gap:5px}
  /* stacked comparison table */
  thead{display:none}
  table,tbody,tr,td{display:block;width:100%}
  tr{padding:12px 14px;border-bottom:1px solid var(--line)}
  tr:last-child{border-bottom:0}
  td{border:0;padding:2px 0}
  td[data-l]::before{content:attr(data-l);display:block;font-size:11.5px;font-weight:800;color:#1e3a8a;letter-spacing:.04em;margin-bottom:1px}
  td.cname{display:flex;align-items:center;gap:7px;font-weight:800;font-size:16px;margin-bottom:6px}
  td.cname::before{display:none}
  td.cnum{display:none}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

HEAD = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>🇯🇵 우리 가족의 일본 여행 선택 페이지</title>
<meta name="description" content="이번 설날, 우리 가족이 갈 일본 여행지 7곳(나고야+시라카와고, 시즈오카+후지노미야+후지산, 하코다테+아오모리 근교, 기타큐슈+시모노세키, 벳푸+유후인+아프리칸 사파리, 돗토리+요나고+마쓰에, 히로시마+미야지마)을 사진으로 비교하고 아이들이 직접 투표하는 페이지. 렌터카 없이 대중교통으로 가는 일정이에요.">
<meta name="theme-color" content="#0b1736">
<meta property="og:title" content="🇯🇵 우리 가족의 일본 여행 선택 페이지">
<meta property="og:description" content="이번 설날 어디로 떠나볼까? 일본 후보 7곳을 사진으로 구경하고 우리 가족 여행지를 골라보세요.">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%87%AF%F0%9F%87%B5%3C/text%3E%3C/svg%3E">
<style>__CSS__</style>
</head>
<body>
<a class="skip" href="#vote">투표로 바로 가기</a>
"""


def build():
    out = [HEAD.replace("__CSS__", CSS)]
    # hero
    out.append('<header class="hero">\n  <div class="wrap hero-inner">\n')
    out.append('    <p class="kicker">설날 연휴 · 가족 여행 후보 7곳</p>\n')
    out.append("    <h1>🇯🇵 우리 가족의 일본 여행 선택 페이지</h1>\n")
    out.append('    <p class="hero-sub">이번 설날 어디로 떠나볼까?</p>\n')
    out.append('    <p class="hero-lead">이번 설날에는 일본으로 여행을 떠나요! 눈 덮인 마을, 커다란 후지산, 사자와 기린이 있는 사파리, 바다 위의 빨간 문까지. 사진을 구경하고 가장 가고 싶은 곳을 골라보세요.</p>\n')
    out.append('    <div class="hero-pics">\n')
    for code, alt in (("04", "눈 덮인 시라카와고 마을"), ("15", "호수 너머의 후지산"), ("61", "아프리칸 사파리의 사자")):
        out.append(f'      <figure>{media(code, alt, "(max-width:640px) 30vw, 280px")}</figure>\n')
    out.append('    </div>\n')
    out.append('    <nav class="quick" aria-label="지역 바로가기">\n')
    for r in REGIONS:
        out.append(f'      <a href="#{r["id"]}">{r["emoji"]} {r["num"]} {html.escape(r["name"])}</a>\n')
    out.append('      <a class="vote" href="#vote">🏆 우리 가족 투표</a>\n')
    out.append('    </nav>\n  </div>\n</header>\n\n<main>\n<div class="wrap">\n')

    # regions
    for r in REGIONS:
        out.append(f'<section class="region" id="{r["id"]}" style="--c:{r["color"]}" aria-labelledby="h-{r["id"]}">\n')
        out.append('  <div class="region-head">\n')
        out.append(f'    <span class="num" aria-hidden="true">{r["num"]}</span>\n')
        out.append(f'    <div><h2 id="h-{r["id"]}">{r["emoji"]} {html.escape(r["name"])}</h2>\n')
        out.append(f'      <p class="tagline">{html.escape(r["tagline"])}</p></div>\n')
        out.append(f'    <a class="maplink" href="https://www.google.com/maps/search/?api=1&amp;query={r["map_q"]}" target="_blank" rel="noopener">📍 지도에서 보기</a>\n')
        out.append('  </div>\n')
        out.append(f'  <h3 class="headline">{html.escape(r["headline"])}</h3>\n')
        out.append('  <div class="intro">\n    <h4>여기는 어떤 곳일까?</h4>\n')
        out.append(f'    <p>{html.escape(r["desc"])}</p>\n  </div>\n')
        out.append('  <div class="gallery">\n')
        for code, alt in r["gallery"]:
            out.append(f'    <figure>{media(code, alt, "(max-width:640px) 31vw, 300px")}</figure>\n')
        out.append('  </div>\n')
        out.append('  <h4 class="block-title">가서 할 수 있는 재미있는 것</h4>\n')
        out.append('  <div class="acts">\n')
        for i, (code, title, body) in enumerate(r["acts"], 1):
            alt = f'{r["name"]} 체험 {i}: {title}'
            out.append('    <article class="act">\n')
            out.append(f'      <figure>{media(code, alt, "(max-width:640px) 45vw, 320px")}</figure>\n')
            out.append(f'      <div class="act-body"><span class="step" aria-hidden="true">{i}</span>\n')
            out.append(f'        <div><h5>{html.escape(title)}</h5><p>{html.escape(body)}</p></div></div>\n')
            out.append('    </article>\n')
        out.append('  </div>\n')
        out.append(f'  <h4 class="block-title">{html.escape(r["food_title"])}</h4>\n')
        foods_cls = "foods"
        if r.get("foods_cols") == 3:
            foods_cls = "foods threeup"
        elif r.get("foods_cols") == 2:
            foods_cls = "foods twoup"
        out.append(f'  <div class="{foods_cls}">\n')
        for code, name, body in r["foods"]:
            out.append('    <article class="food">\n')
            out.append(f'      <figure>{media(code, name + " 사진", "(max-width:640px) 45vw, 240px")}</figure>\n')
            out.append(f'      <div class="fb"><h5>{html.escape(name)}</h5><p>{html.escape(body)}</p></div>\n')
            out.append('    </article>\n')
        out.append('  </div>\n')
        out.append('  <div class="twocol">\n')
        out.append(f'    <div class="rec"><h5>이런 친구에게 추천!</h5><p>{html.escape(r["recommend"])}</p></div>\n')
        out.append(f'    <div class="note"><h5>부모님 참고 메모</h5><p>{html.escape(r["note"])}</p></div>\n')
        out.append('  </div>\n</section>\n\n')

    # vote
    out.append('<section class="vote" id="vote" aria-labelledby="h-vote">\n')
    out.append('  <h2 id="h-vote">🏆 우리 가족 여행지 투표!</h2>\n')
    out.append('  <p class="vlead">이제 일곱 곳을 모두 구경했어요. 어디가 가장 마음에 들었나요?<br>아이들이 직접 골라보세요! 두세 곳을 골라도 괜찮아요.</p>\n')
    out.append('  <div class="vstep">\n    <h3><span class="n" aria-hidden="true">1</span> 내가 가고 싶은 여행지는?<span class="cnt" id="cnt">0곳 선택</span></h3>\n')
    out.append('    <div class="opts" role="group" aria-label="가고 싶은 여행지">\n')
    for r in REGIONS:
        out.append(f'      <label class="opt"><input type="checkbox" name="place" value="{r["id"]}">'
                   f'<span class="box">{media(r["vote_img"], r["name"] + " 대표 사진", "45vw, 320px")}'
                   f'<span class="lb">{r["emoji"]} {html.escape(r["vote_label"])}<small>{html.escape(r["vote_sub"])}</small></span></span></label>\n')
    out.append('    </div>\n  </div>\n')
    out.append('  <div class="vstep">\n    <h3><span class="n" aria-hidden="true">2</span> 이곳이 마음에 드는 이유는?</h3>\n')
    out.append('    <div class="chips" role="radiogroup" aria-label="마음에 드는 이유">\n')
    for rid, emo, label in REASONS:
        out.append(f'      <label class="chip"><input type="radio" name="reason" value="{rid}">'
                   f'<span>{emo} {html.escape(label)}</span></label>\n')
    out.append('    </div>\n  </div>\n')
    out.append('  <div class="picked">\n    <p class="plabel">내가 고른 여행지</p>\n')
    out.append('    <p class="pname" id="pname">아직 고르지 않았어요</p>\n')
    out.append('    <p class="preason" id="preason">마음에 드는 이유도 함께 골라보세요.</p>\n  </div>\n')
    out.append('  <button class="done" id="done" type="button" disabled>🗳️ 이 선택으로 투표하기!</button>\n')
    out.append('  <p class="hint" id="hint">여행지를 한 곳 이상 고르면 버튼이 켜져요.</p>\n')
    out.append('  <div class="result" id="result" role="status" aria-live="polite">\n')
    out.append('    <p class="emoji" id="rEmoji">🎉</p>\n')
    out.append('    <p class="r1">투표 완료 · 우리 가족의 선택</p>\n')
    out.append('    <p class="r2" id="rName"></p>\n')
    out.append('    <p class="r3" id="rReason"></p>\n')
    out.append('    <p class="r4" id="rDate"></p>\n')
    out.append('    <button class="reset" id="reset" type="button">다시 고르기</button>\n')
    out.append('  </div>\n')
    out.append('  <div class="tally" id="tally">\n')
    out.append('    <div class="tally-head">\n')
    out.append('      <h3>📊 지금까지 누적 투표 현황</h3>\n')
    out.append('      <span class="tally-sum" id="tallySum">0회 투표 · 총 0표</span>\n')
    out.append('    </div>\n')
    out.append('    <ul class="tally-list" id="tallyList"></ul>\n')
    out.append('    <p class="tally-note">이 기기(브라우저)에 누적 저장돼요. 가족이 차례로 선택하고 투표해 보세요!</p>\n')
    out.append('    <div class="tally-foot"><button class="tally-reset" id="tallyReset" type="button">🔄 투표 리셋</button></div>\n')
    out.append('  </div>\n</section>\n\n')

    # parents
    out.append('<section class="parents" id="parents" aria-labelledby="h-parents">\n')
    out.append('  <h2 id="h-parents">🧭 부모님을 위한 한눈에 비교</h2>\n')
    out.append('  <p class="sub">설날 연휴에 4~6세 아이와 함께, <strong>렌터카 없이</strong> 대중교통과 일일투어만으로 간다면 — 무엇을 보고, 아이가 좋아할 것과 이동할 때 미리 알아둘 점을 정리했어요.</p>\n')
    out.append('  <div class="tablewrap"><table>\n    <thead><tr><th colspan="2">지역</th><th>한 줄 특징</th><th>아이들이 좋아할 것</th><th>렌터카 없이</th><th>어른이 미리 알아둘 점</th></tr></thead>\n    <tbody>\n')
    for num, emo, name, feat, kids, transit, caution in COMPARE:
        cls = {"매우 좋음": "p3", "좋음": "p2", "보통": "p1"}.get(transit, "p1")
        out.append(f'      <tr><td class="cnum" style="font-weight:800;color:#1e3a8a;white-space:nowrap">{num}</td>'
                   f'<td class="cname">{emo} {html.escape(name)}</td>'
                   f'<td data-l="한 줄 특징" class="t1">{html.escape(feat)}</td>'
                   f'<td data-l="아이들이 좋아할 것">{html.escape(kids)}</td>'
                   f'<td data-l="렌터카 없이"><span class="pill {cls}">{html.escape(transit)}</span></td>'
                   f'<td data-l="어른이 미리 알아둘 점" class="t1">{html.escape(caution)}</td></tr>\n')
    out.append('    </tbody>\n  </table></div>\n')
    out.append('  <h3 style="margin-top:26px;font-size:17px">🔗 공식 관광 안내 링크</h3>\n')
    out.append('  <div class="links">\n')
    for title, url, desc in OFFICIAL:
        host = url.split("/")[2]
        out.append(f'    <a class="linkcard" href="{url}" target="_blank" rel="noopener">'
                   f'<span class="lt">{html.escape(title)} ↗</span><span class="ld">{html.escape(desc)}</span>'
                   f'<span class="lu">{html.escape(host)}</span></a>\n')
    out.append('  </div>\n')
    out.append('  <div class="where">\n    <h3>📍 여행지 위치 한눈에</h3>\n')
    out.append('    <p class="s">지도를 누르면 해당 지역이 열려요. 나고야·시즈오카·기타큐슈·벳푸·돗토리·히로시마는 일본을 따라 남서로 이어지고, 하코다테는 북쪽으로 멀리 떨어져 있어요.</p>\n')
    out.append('    <div class="locs">\n')
    for emo, name, coord, q in LOCATIONS:
        out.append(f'      <div class="loc"><div class="ln">{emo} {html.escape(name)}</div>'
                   f'<div class="lc">{coord}</div>'
                   f'<a href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">지도 열기 ↗</a></div>\n')
    out.append('    </div>\n  </div>\n')
    out.append('  <div class="tipcard">\n    <h3>💡 이렇게 골라보면 재미있어요</h3>\n')
    out.append('    <p>아이들에게 먼저 사진만 보여주고 각자 한 곳씩 고르게 해봐. 그다음 두 아이가 고른 이유를 들어보면 실제 여행지 결정이 훨씬 재미있을 거야.</p>\n')
    out.append('    <p>특히 이번 후보들은 성격이 확실히 달라서 아이들의 취향이 어디에 가까운지 확인하기 좋겠어!</p>\n')
    out.append('  </div>\n</section>\n\n</div>\n</main>\n')

    out.append('<footer><div class="wrap">\n')
    out.append('  <p>🇯🇵 우리 가족의 일본 여행 선택 페이지 · 2026년 11월 30일 제작 (7곳 확장)</p>\n')
    out.append('  <p>여행지 설명과 사진은 가족이 나눈 ChatGPT 대화(<a href="https://chatgpt.com/share/6b0d508a-2f38-83ec-96cf-353b8f663c68" target="_blank" rel="noopener">공유 링크</a>)의 마지막 정리에서 가져왔고, 사진은 그 대화에 쓰인 웹 검색 결과 이미지를 내려받아 저장했어요.</p>\n')
    out.append('</div></footer>\n')

    places_js = {
        r["id"]: {"emoji": r["emoji"], "label": r["vote_label"], "full": f'{r["emoji"]} {r["name"]}',
                 "color": r["color"]}
        for r in REGIONS
    }
    place_ids = [r["id"] for r in REGIONS]
    reasons_js = {rid: label for rid, emo, label in REASONS}
    JS = """
<script>
(function(){
  var KEY='japan-family-trip-choice-v2';
  var TKEY='japan-family-trip-tally-v1';
  var PLACES=__PLACES__;
  var PLACE_IDS=__PLACE_IDS__;
  var REASONS=__REASONS__;
  var pname=document.getElementById('pname'), preason=document.getElementById('preason');
  var done=document.getElementById('done'), hint=document.getElementById('hint');
  var cnt=document.getElementById('cnt');
  var result=document.getElementById('result'), rName=document.getElementById('rName');
  var rReason=document.getElementById('rReason'), rEmoji=document.getElementById('rEmoji');
  var rDate=document.getElementById('rDate'), reset=document.getElementById('reset');
  var tallySum=document.getElementById('tallySum'), tallyList=document.getElementById('tallyList');
  var tallyReset=document.getElementById('tallyReset');
  var SEL='input[name="place"]';
  var ALL='input[name="place"],input[name="reason"]';
  function selected(){
    return Array.prototype.map.call(document.querySelectorAll(SEL+':checked'), function(e){return e.value;});
  }
  function pick(n){var e=document.querySelector('input[name="'+n+'"]:checked');return e?e.value:null;}
  function names(list){return list.filter(function(v){return PLACES[v];}).map(function(v){return PLACES[v].full;});}
  function clearSelection(){
    Array.prototype.forEach.call(document.querySelectorAll(ALL),function(el){el.checked=false;});
  }
  function refresh(){
    var sel=selected(), r=pick('reason'), list=names(sel);
    cnt.textContent = sel.length+'곳 선택';
    pname.textContent = list.length ? list.join(' · ') : '아직 고르지 않았어요';
    preason.textContent = r ? '선택 이유: '+REASONS[r] : '마음에 드는 이유도 함께 골라볼 수 있어요.';
    done.disabled = sel.length===0;
    hint.textContent = sel.length ? '이제 버튼을 눌러 투표해요.' : '여행지를 한 곳 이상 고르면 버튼이 켜져요.';
  }
  function show(saved){
    if(!saved) return;
    var list=names(saved.places||[]);
    if(!list.length) return;
    rEmoji.textContent = list.length===1 ? PLACES[saved.places[0]].emoji : '🎉';
    rName.textContent = list.join(' · ');
    rReason.textContent = saved.reason ? '선택 이유: '+(REASONS[saved.reason]||'-') : list.length+'곳을 골랐어요!';
    var d=saved.at?new Date(saved.at):null;
    rDate.textContent = d ? ('기록한 날: '+d.getFullYear()+'. '+(d.getMonth()+1)+'. '+d.getDate()+'.') : '';
    result.classList.add('show');
  }
  // ---------- 누적 표수 ----------
  function emptyTally(){return {counts:{},votes:0,history:[]};}
  function loadTally(){
    var t=emptyTally();
    try{
      var raw=localStorage.getItem(TKEY);
      if(!raw) return t;
      var s=JSON.parse(raw);
      if(!s||typeof s!=='object') return t;
      if(s.counts&&typeof s.counts==='object'){
        PLACE_IDS.forEach(function(id){
          var n=parseInt(s.counts[id],10);
          if(n>0) t.counts[id]=n;
        });
      }
      t.votes=parseInt(s.votes,10)||0;
      if(Object.prototype.toString.call(s.history)==='[object Array]') t.history=s.history.slice(0,10);
    }catch(e){}
    return t;
  }
  function saveTally(t){try{localStorage.setItem(TKEY,JSON.stringify(t));}catch(e){}}
  var rows=[];
  PLACE_IDS.forEach(function(id){
    var li=document.createElement('li'); li.className='trow';
    var tl=document.createElement('span'); tl.className='tl';
    var tr=document.createElement('span'); tr.className='tr';
    var nm=document.createElement('span'); nm.className='nm'; nm.textContent=PLACES[id].emoji+' '+PLACES[id].label;
    tl.appendChild(tr); tl.appendChild(nm);
    var tc=document.createElement('span'); tc.className='tc';
    var bar=document.createElement('span'); bar.className='tbar';
    var fill=document.createElement('i'); fill.style.background=PLACES[id].color||'#2563eb';
    bar.appendChild(fill);
    li.appendChild(tl); li.appendChild(tc); li.appendChild(bar);
    tallyList.appendChild(li);
    rows.push({id:id,li:li,tr:tr,tc:tc,fill:fill});
  });
  function renderTally(t){
    var max=0, tot=0;
    PLACE_IDS.forEach(function(id){var n=(t.counts&&t.counts[id])||0; if(n>max)max=n; tot+=n;});
    rows.forEach(function(row){
      var n=(t.counts&&t.counts[row.id])||0;
      row.tc.textContent=n+'표';
      row.fill.style.width = max>0 ? (n/max*100)+'%' : '0%';
      var lead = max>0 && n===max;
      row.li.className = lead ? 'trow lead' : 'trow';
      row.tr.textContent = lead ? '🥇' : '';
    });
    tallySum.textContent = (t.votes||0)+'회 투표 · 총 '+tot+'표';
  }
  function save(){
    var sel=selected();
    if(!sel.length) return;
    var s={places:sel,reason:pick('reason'),at:Date.now()};
    try{localStorage.setItem(KEY,JSON.stringify(s));}catch(e){}
    var t=loadTally();
    sel.forEach(function(id){ if(PLACES[id]) t.counts[id]=(t.counts[id]||0)+1; });
    t.votes=(t.votes||0)+1;
    t.history=[{places:sel,reason:s.reason,at:s.at}].concat(t.history||[]).slice(0,10);
    saveTally(t);
    show(s);
    renderTally(t);
    clearSelection();
    refresh();
    hint.textContent='투표 완료! 다음 사람도 골라보세요.';
    result.scrollIntoView({behavior:'smooth',block:'center'});
  }
  function restore(){
    renderTally(loadTally());
  }
  document.querySelectorAll(ALL).forEach(function(el){
    el.addEventListener('change',function(){refresh();});
  });
  done.addEventListener('click',save);
  reset.addEventListener('click',function(){
    try{localStorage.removeItem(KEY);}catch(e){}
    clearSelection();
    result.classList.remove('show'); refresh();
  });
  tallyReset.addEventListener('click',function(){
    if(!window.confirm('지금까지 누적된 투표 결과를 모두 0표로 초기화할까요?')) return;
    try{localStorage.removeItem(TKEY);}catch(e){}
    try{localStorage.removeItem(KEY);}catch(e){}
    clearSelection();
    result.classList.remove('show');
    renderTally(emptyTally());
    refresh();
    hint.textContent='누적 투표를 0표로 초기화했어요.';
  });
  refresh(); restore();
})();
</script>
</body>
</html>
""".replace("__PLACES__", json.dumps(places_js, ensure_ascii=False)).replace("__REASONS__", json.dumps(reasons_js, ensure_ascii=False)).replace("__PLACE_IDS__", json.dumps(place_ids))

    out.append(JS)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write("".join(out))
    print("wrote index.html", os.path.getsize("index.html"), "bytes")


if __name__ == "__main__":
    build()

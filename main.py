from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from st11_Search import SearchManager
from st11_Detail import DetailManager
from st11_Category import CategoryManager

import time

def main():
    # 셀레니움 설정
    s = Service()
    options = Options()
    options.add_experimental_option("detach", True)
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    options.add_argument("start-maximized")

    driver = webdriver.Chrome(service=s, options=options)
    driver.get('https://www.11st.co.kr')
    time.sleep(3)

    # 각 모듈의 매니저 클래스 인스턴스 생성
    search_manager = SearchManager(driver)
    detail_manager = DetailManager(driver)
    category_manager = CategoryManager(driver)

    # ===========================================
    # TC_SCH_001: 상품 검색 → 결과 검증
    # ===========================================
    search_manager.search_product("노트북")

    # ===========================================
    # TC_SCH_002: 검색 결과 정렬 (낮은가격순)
    # ===========================================
    search_manager.sort_by_low_price()

    # ===========================================
    # TC_SCH_003: 검색 결과 정렬 (높은가격순)
    # ===========================================
    search_manager.sort_by_high_price()

    # ===========================================
    # TC_PAG_001: 검색 결과 페이징
    # ===========================================
    search_manager.go_to_page_2()

    # ===========================================
    # TC_DTL_001: 상품 상세 페이지 진입
    # ===========================================
    # 다시 검색 후 상세 진입
    search_manager.search_product("노트북")
    detail_manager.go_to_product_detail()

    # ===========================================
    # TC_CAT_001: 카테고리 네비게이션
    # ===========================================
    driver.get('https://www.11st.co.kr')
    time.sleep(3)
    category_manager.navigate_category()

    print("\n===== 모든 테스트 완료 =====")

if __name__ == "__main__":
    main()

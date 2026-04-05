from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import time
import re

class SearchManager:
    def __init__(self, driver):
        self.driver = driver

    def search_product(self, keyword):
        """상품 검색 TC_SCH_001"""
        time.sleep(2)
        search_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '#tSearch > form > fieldset > input'))
        )
        search_input.clear()
        search_input.send_keys(keyword)
        search_input.send_keys(Keys.ENTER)
        time.sleep(3)

        # 검증: 검색 결과 상품이 1개 이상 존재하는지 확인
        products = self.driver.find_elements(By.CSS_SELECTOR, '.c-search-list__item')
        if len(products) > 0:
            print(f"[PASS] SCH_001: '{keyword}' 검색 결과 {len(products)}개 상품 표시")
        else:
            print(f"[FAIL] SCH_001: '{keyword}' 검색 결과 없음")

    def sort_by_low_price(self):
        """낮은가격순 정렬 TC_SCH_002"""
        time.sleep(2)
        try:
            sort_dropdown = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '#layBodyWrap > div > div > div.l_search_content > div.search_content > div.c_search_sorting > div > div > div')))
            sort_dropdown.click()
            
            sort_low_price = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '#layBodyWrap > div > div > div.l_search_content > div.search_content > div.c_search_sorting > div > div > div > ul > li:nth-child(3)'))
            )
            sort_low_price.click()
            time.sleep(3)

            # 검증: 상위 5개 상품 가격이 오름차순인지 확인
            prices = self._get_product_prices(5)
            if prices and all(prices[i] <= prices[i+1] for i in range(len(prices)-1)):
                print(f"[PASS] SCH_002: 낮은가격순 정렬 정상 - 가격: {prices}")
            else:
                print(f"[FAIL] SCH_002: 낮은가격순 정렬 비정상 - 가격: {prices}")
        except Exception as e:
            print(f"[FAIL] SCH_002: 낮은가격순 정렬 실패 - {e}")

    def sort_by_high_price(self):
        """높은가격순 정렬 TC_SCH_003"""
        time.sleep(2)
        try:
            sort_dropdown = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '#layBodyWrap > div > div > div.l_search_content > div.search_content > div.c_search_sorting > div > div > div')))
            sort_dropdown.click()
            
            sort_high_price = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '#layBodyWrap > div > div > div.l_search_content > div.search_content > div.c_search_sorting > div > div > div > ul > li:nth-child(6)'))
            )
            sort_high_price.click()
            time.sleep(3)

            # 검증: 상위 5개 상품 가격이 내림차순인지 확인
            prices = self._get_product_prices(5)
            if prices and all(prices[i] >= prices[i+1] for i in range(len(prices)-1)):
                print(f"[PASS] SCH_003: 높은가격순 정렬 정상 - 가격: {prices}")
            else:
                print(f"[FAIL] SCH_003: 높은가격순 정렬 비정상 - 가격: {prices}")
        except Exception as e:
            print(f"[FAIL] SCH_003: 높은가격순 정렬 실패 - {e}")

    def go_to_page_2(self):
        """2페이지 이동 TC_PAG_001"""
        time.sleep(2)
        try:
            # 1페이지 첫 번째 상품명 저장
            first_page_products = self.driver.find_elements(By.CSS_SELECTOR, '.c-search-list__item')
            first_page_first_name = first_page_products[0].text if first_page_products else ""

            # 2페이지 클릭
            page_2_btn = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '#layBodyWrap > div > div > div.l_search_content > div.search_content > nav > ul > li:nth-child(2) > a'))
            )
            page_2_btn.click()
            time.sleep(3)

            # 검증: 2페이지 첫 번째 상품이 1페이지와 다른지 확인
            second_page_products = self.driver.find_elements(By.CSS_SELECTOR, '.c-search-list__item')
            second_page_first_name = second_page_products[0].text if second_page_products else ""

            if second_page_first_name and first_page_first_name != second_page_first_name:
                print(f"[PASS] PAG_001: 2페이지 이동 정상 - 상품 목록 변경 확인")
            else:
                print(f"[FAIL] PAG_001: 2페이지 이동 비정상 - 상품 목록 동일")
        except Exception as e:
            print(f"[FAIL] PAG_001: 2페이지 이동 실패 - {e}")

    def _get_product_prices(self, count):
        """상품 가격 추출 (내부 헬퍼 메서드)"""
        try:
            price_elements = self.driver.find_elements(By.CSS_SELECTOR, '.c-card-item__price')
            prices = []
            for el in price_elements[:count]:
                price_text = re.sub(r'[^\d]', '', el.text)
                if price_text:
                    prices.append(int(price_text))
            return prices
        except Exception:
            return []

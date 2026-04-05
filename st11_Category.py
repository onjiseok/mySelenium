from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains

import time

class CategoryManager:
    def __init__(self, driver):
        self.driver = driver

    def navigate_category(self):
        """카테고리 페이지 이동 TC_CAT_001 (가전/디지털 > PC부품 > 그래픽카드)"""
        time.sleep(2)
        try:
            # 카테고리 메뉴 버튼 클릭
            category_btn = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[class*="category"], .c_gnb_category, .gnb_category'))
            )
            category_btn.click()
            time.sleep(2)

            # 가전/디지털 카테고리 선택
            digital_category = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, '가전'))
            )
            digital_category.click()
            time.sleep(2)

            # PC부품 하위 카테고리 선택
            pc_parts = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, 'PC부품'))
            )
            pc_parts.click()
            time.sleep(2)

            # 그래픽카드 선택
            gpu = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, '그래픽카드'))
            )
            gpu.click()
            time.sleep(3)

            # 검증: 카테고리 페이지 이동 확인
            current_url = self.driver.current_url
            page_title = self.driver.title

            # 상품 목록 존재 여부 확인
            products = self.driver.find_elements(By.CSS_SELECTOR, '[id*="thisClick_"]')

            if '그래픽카드' in page_title or '그래픽카드' in current_url or len(products) > 0:
                print(f"[PASS] CAT_001: 카테고리 페이지 이동 정상 - 타이틀: {page_title[:30]}, 상품 {len(products)}개")
            else:
                print(f"[FAIL] CAT_001: 카테고리 페이지 이동 비정상 - 상품 목록 없음")

        except Exception as e:
            print(f"[FAIL] CAT_001: 카테고리 네비게이션 실패 - {e}")

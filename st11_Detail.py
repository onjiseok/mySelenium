from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import time

class DetailManager:
    def __init__(self, driver):
        self.driver = driver

    def go_to_product_detail(self):
        """상품 상세 페이지 진입 TC_DTL_001"""
        time.sleep(2)
        try:
            # 첫 번째 상품 클릭
            first_product = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '.c-search-list__item'))
            )
            first_product.click()
            time.sleep(3)

            # 새 탭이 열리는 경우 처리
            if len(self.driver.window_handles) > 1:
                self.driver.switch_to.window(self.driver.window_handles[-1])
                time.sleep(2)

            # 검증: 상품명 존재 여부 (상세페이지 내 상품 타이틀)
            product_name = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '.c_product_info_title .title'))
            )

            # 검증: 가격 존재 여부
            product_price = self.driver.find_elements(By.CSS_SELECTOR, '.c-product-price__original, .c-product-price__sale, [class*="price"] .value')

            if product_name.text and len(product_price) > 0:
                print(f"[PASS] DTL_001: 상세 페이지 진입 정상 - 상품명: {product_name.text[:30]}...")
            else:
                print(f"[FAIL] DTL_001: 상세 페이지 진입 비정상 - 상품명 또는 가격 미표시")

            # 원래 탭으로 복귀
            if len(self.driver.window_handles) > 1:
                self.driver.close()
                self.driver.switch_to.window(self.driver.window_handles[0])
                time.sleep(1)

        except Exception as e:
            print(f"[FAIL] DTL_001: 상세 페이지 진입 실패 - {e}")
            # 에러 시에도 원래 탭 복귀 시도
            if len(self.driver.window_handles) > 1:
                self.driver.close()
                self.driver.switch_to.window(self.driver.window_handles[0])

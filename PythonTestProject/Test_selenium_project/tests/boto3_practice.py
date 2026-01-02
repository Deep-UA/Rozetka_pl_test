import time

import boto3
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from webbrowser import Chrome
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from moto import mock_aws

@pytest.fixture(scope="session")
def s3_client():
    return boto3.resource("s3")

@mock_aws
def test_create_bucket(s3_client):
    for bucket in s3_client.buckets.all():
        print(bucket.name)


cloudwatch = boto3.client('cloudwatch')

def test_cloudwatch():
    cw = cloudwatch
    alarms = cw.get_paginator('describe_alarms').paginate(StateValue='INSUFFICIENT_DATA')
    print(alarms)


@pytest.fixture(scope="session")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_google(driver):
    driver.get("https://www.google.com/?hl=uk")
    driver.find_element(By.CSS_SELECTOR, "#L2AGLb > div").click()
    search_box = driver.find_element(By.NAME, 'q')
    search_box.send_keys('google')
    search_box.send_keys(Keys.RETURN)


    time.sleep(3)

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


def scrape_linkedin_job(job_url: str):
    """Scrapes basic details from a LinkedIn job posting."""

    chrome_options = Options()
    chrome_options.add_argument("user-data-dir=/Users/sirimunigunti/Library/Application Support/Google/Chrome/Default")

    # Start Chrome (make sure you have chromedriver installed)
    driver = webdriver.Chrome()
    driver.get(job_url)
    time.sleep(2)  # wait for page to load

    try:
        modal_container = driver.find_element(By.CLASS_NAME, "top-level-modal-container")
        sign_in_modal = modal_container.find_element(By.ID, "base-contextual-sign-in-modal")
        close_button = sign_in_modal.find_element(By.CLASS_NAME, "button.modal_dismiss")
        close_button.click()
        time.sleep(1)
    except:
        pass


    job_data = {
        "Job URL": job_url,
        "Title": "N/A",
        "Company": "N/A",
        "Location": "N/A",
        # "Description": "N/A",
        # "Salary": "N/A",
        "Applicants": "N/A",
        "Posted": "N/A"
    }

    try:
        # Job Title
        try:
            job_data["Title"] = driver.find_element(By.CLASS_NAME, "topcard__title").text
        except:
            pass
        # Company
        try:
            job_data["Company"] = driver.find_element(By.CLASS_NAME, "topcard__org-name-link").text
        except:
            pass

        # Location
        try:
            job_data["Location"] = driver.find_element(By.CLASS_NAME, "topcard__flavor--bullet").text
        except:
            pass

        # Posted Date
        try:
            job_data["Posted"] = driver.find_element(By.CLASS_NAME, "posted-time-ago__text").text
        except:
            pass

        # Number of Applicants
        try:
            job_data["Applicants"] = driver.find_element(By.CLASS_NAME, "num-applicants__caption").text
        except:
            pass

        # # Job Description
        # try:
        #     job_data["Description"] = driver.find_element(By.CLASS_NAME, "show-more-less-html__markup").text
        # except:
        #     pass

        # Salary
        # try:
        #     job_data["Salary"] = driver.find_element(By.CLASS_NAME, "num-applicants__caption").text
        # except:
        #     pass

    except Exception as e:
        print(f"Error scraping job: {e}")

    driver.quit()
    return job_data


if __name__ == "__main__":
    # Example usage
    test_url = "https://www.linkedin.com/jobs/view/software-engineer-fullstack-at-ergo-yc-w25-4281518581?position=1&pageNum=0&refId=wkh47DfU5S5kVLdtOHCX8Q%3D%3D&trackingId=t3Lo8wJ1sCU56kpnTmXggg%3D%3D"
    data = scrape_linkedin_job(test_url)
    print(json.dumps(data, indent=2))



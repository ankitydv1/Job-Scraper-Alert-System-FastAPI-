import requests
from bs4 import BeautifulSoup

def scrape_jobs():
    url = "https://internshala.com/jobs/"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    job_cards = soup.find_all("div", class_="individual_internship")

    jobs = []

    for job in job_cards:
        try:
            title = job.find("div", class_="heading_4_5 profile").text.strip()
            company = job.find("div", class_="heading_6 company_name").text.strip()
            location = job.find("a", class_="location_link").text.strip()

            jobs.append({
                "title": title,
                "company": company,
                "location": location
            })
        except:
            continue

    return jobs

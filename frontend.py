import os
from flask import Flask, render_template, request
import json

from jobScraper import scrape_linkedin_job

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    url = ''
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        if not url:
            error = 'Please enter a LinkedIn job URL.'
        else:
            try:
                job_data = scrape_linkedin_job(url)
                result = json.dumps(job_data, indent=2)
            except Exception as e:
                error = f'Error scraping URL: {e}'

    return render_template('index.html', result=result, error=error, url=url)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5002'))
    app.run(host='127.0.0.1', port=port, debug=True)

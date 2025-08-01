# Buggy Car Rating – Manual & Automated QA Testing

This project showcases both manual and automated testing on a sample buggy web app that allows users to rate cars. The goal was to identify functional and UI bugs, write test cases, and automate repetitive testing tasks using Selenium.


## Key Features Tested

- Login/Logout flow
- Car rating submission
- Page navigation (Popular, Overall, etc.)
- Form validation
- UI/UX behavior in Chrome browser


## Tools Used

| Purpose             | Tool                        |
|---------------------|-----------------------------|
| Manual Testing      | Google Sheets, Excel        |
| Automation Testing  | Selenium WebDriver (Python) |
| Debugging           | Chrome DevTools             |
| Documentation       | Screenshots, PDF Reports    |



##  Manual Testing

- Conducted exploratory testing
- Logged UI and functionality issues
- Wrote formal test cases

## Files:
- `test-cases/buggy_car_manual_testcases.xlsx` – Contains detailed test scenarios and outcomes
- `bug-report-sample.pdf` – Summary of identified bugs with screenshots and severity


##  Automated Testing

- Selenium scripts using Python
- Tested login, rating submission, and navigation
- Used assertions to verify results

## Files:
- `selenium-scripts/login_test.py`
- `selenium-scripts/rating_submission_test.py`


##  Sample Bugs Found

- Overlapping rating button on small screen
- Missing field validation messages
- Broken "Popular Models" navigation link

See `/screenshots/` for evidence.


##  Outcome

- Gained hands-on experience in functional testing
- Practiced real-world test reporting and automation
- Improved understanding of QA documentation


##  App Under Test

[https://buggy-car-rating.herokuapp.com/](https://buggy-car-rating.herokuapp.com/)


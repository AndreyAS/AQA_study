from selene import browser, have
import os

def test_complete_practice_form():
    browser.open('/automation-practice-form')

    browser.element('#firstName').type('Ivan')
    browser.element('#lastName').type('Ivanov')
    browser.element('#userEmail').type('ivanov@example.com')
    browser.element('[for="gender-radio-1"]').click()
    browser.element('#userNumber').type('9991234567')
    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').type('May')
    browser.element('.react-datepicker__year-select').type('1995')
    browser.element('.react-datepicker__day--015').click()
    browser.element('#subjectsInput').type('Maths').press_enter()
    browser.element('[for="hobbies-checkbox-1"]').click()
    browser.element('#uploadPicture').send_keys(os.path.abspath(os.path.join('hw_01', 'test.png')))

    browser.element('#currentAddress').type('Lenina street, 10')
    browser.element('#state').click()
    browser.element('#react-select-3-option-0').click()
    browser.element('#city').click()
    browser.element('#react-select-4-option-0').click()
    browser.element('#submit').click()

    browser.all('.table-responsive td').even.should(
        have.exact_texts(
            'Ivan Ivanov',
            'ivanov@example.com',
            'Male',
            '9991234567',
            '15 May,1995',
            'Maths',
            'Sports',
            'test.png',
            'Lenina street, 10',
            'NCR Delhi',
        )
    )


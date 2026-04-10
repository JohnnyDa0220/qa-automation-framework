*** Settings ***
Library    SeleniumLibrary

*** Keywords ***
Open Login Page
    Open Browser    https://example.com/login    chrome

Login With Credentials
    [Arguments]    ${username}    ${password}
    Input Text    id=username    ${username}
    Input Text    id=password    ${password}
    Click Button    id=login
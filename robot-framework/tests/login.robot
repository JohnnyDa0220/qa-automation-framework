*** Settings ***
Resource    ../resources/keywords.robot
Suite Setup    Open Login Page
Suite Teardown    Close Browser

*** Test Cases ***
Valid Login
    Login With Credentials    testuser    password123
    Title Should Contain    Dashboard
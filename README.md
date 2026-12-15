# JWTAuthentication
JWT Authentication demo

advanced concepts
1) Depends
2) password_hash
3) OAuth2PasswordBearer
4) OAuth2PasswordRequestForm


in fronend use this function to check the login
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

import axios from "axios";

const BASE_URL = "http://localhost:8000";

const login = async () => {
    try {
        const formData = new URLSearchParams();

        formData.append("username", "mahesh");
        formData.append("password", "password123");

        const response = await axios.post(
            `${BASE_URL}/login`,
            formData,
            {
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded"
                }
            }
        );

        console.log("Access Token:", response.data.access_token);
        console.log("Token Type:", response.data.token_type);

    } catch (error) {
        console.error("Login failed:", error.response?.data || error.message);
    }
};

export default login;
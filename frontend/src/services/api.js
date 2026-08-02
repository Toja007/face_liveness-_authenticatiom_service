import axios from "axios";
import Webcam from "react-webcam";
import { useRef, useState } from "react";
import api from "./services/api";

const api = axios.create({
    baseURL: "http://127.0.0.1:8000",
});

export default api;
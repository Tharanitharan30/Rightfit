import axios from 'axios'

// Replace with YOUR machine's IP — not localhost
// localhost won't work on a physical phone
const BASE_URL = 'http://192.168.1.5:8000/api'

const API = axios.create({ baseURL: BASE_URL, timeout: 10000 })

export const predictCalories = (food, portionG) =>
  API.post('/predict-calories/', { food, portion_g: portionG })

export const getMeals    = (date) => API.get(`/meals/?date=${date}`)
export const saveMeal    = (meal) => API.post('/meals/', meal)
export const deleteMeal  = (id)   => API.delete(`/meals/${id}/`)

export const getWorkouts = (date) => API.get(`/workouts/?date=${date}`)
export const saveWorkout = (w)    => API.post('/workouts/', w)

export const getWater    = ()     => API.get('/water/')
export const updateWater = (action) => API.post('/water/', { action })

export const getWeeklyStats = () => API.get('/stats/weekly/')
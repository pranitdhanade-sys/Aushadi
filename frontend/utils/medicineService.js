/**
 * Medicines API service
 */
import api from './authService';

export const medicineService = {
  getMedicines: (page = 1, limit = 20) => 
    api.get(`/medications/list/?page=${page}&limit=${limit}`),
  
  getMedicineDetail: (slug) => 
    api.get(`/medications/detail/${slug}/`),
  
  searchMedicines: (query) => 
    api.post('/medications/search/', { query }),
  
  filterMedicines: (filters) => 
    api.post('/medications/filter/', filters),
  
  getHealthConditions: () => 
    api.get('/medications/health-conditions/'),
  
  getRecommendations: (conditionId, ageGroup) => 
    api.post('/medications/health-conditions/', { 
      condition_id: conditionId, 
      age_group: ageGroup 
    }),
  
  addReview: (medicineId, review) => 
    api.post('/medications/review/', { 
      medicine: medicineId, 
      ...review 
    }),
};

export default medicineService;

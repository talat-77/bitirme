using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Text.Json.Serialization;
using System.Threading.Tasks;

namespace AlzheimersApiClient
{
    /// <summary>
    /// Alzheimer Hastalığı Tahmin API'sini kullanmak için HttpClient
    /// </summary>
    public class AlzheimersApiService
    {
        private readonly HttpClient _httpClient;
        private const string ApiBaseUrl = "http://localhost:8000";

        public AlzheimersApiService(HttpClient httpClient = null)
        {
            _httpClient = httpClient ?? new HttpClient();
        }

        /// <summary>
        /// API sağlık durumunu kontrol et
        /// </summary>
        public async Task<HealthCheckResponse> HealthCheckAsync()
        {
            try
            {
                var response = await _httpClient.GetAsync($"{ApiBaseUrl}/health");
                response.EnsureSuccessStatusCode();

                var content = await response.Content.ReadAsAsync<HealthCheckResponse>();
                return content;
            }
            catch (Exception ex)
            {
                throw new Exception("API sağlık kontrolü başarısız oldu.", ex);
            }
        }

        /// <summary>
        /// Tek bir hasta için Alzheimer tahmini yap
        /// </summary>
        public async Task<PredictionResponse> PredictAsync(PatientDataRequest patientData)
        {
            try
            {
                var json = System.Text.Json.JsonSerializer.Serialize(patientData);
                var content = new StringContent(
                    json,
                    System.Text.Encoding.UTF8,
                    "application/json"
                );

                var response = await _httpClient.PostAsync(
                    $"{ApiBaseUrl}/predict",
                    content
                );

                response.EnsureSuccessStatusCode();

                var responseContent = await response.Content.ReadAsAsync<PredictionResponse>();
                return responseContent;
            }
            catch (Exception ex)
            {
                throw new Exception("Tahmin yapılamadı.", ex);
            }
        }

        /// <summary>
        /// Birden fazla hasta için toplu tahmin yap
        /// </summary>
        public async Task<BatchPredictionResponse> BatchPredictAsync(
            List<PatientDataRequest> patientsData)
        {
            try
            {
                var json = System.Text.Json.JsonSerializer.Serialize(patientsData);
                var content = new StringContent(
                    json,
                    System.Text.Encoding.UTF8,
                    "application/json"
                );

                var response = await _httpClient.PostAsync(
                    $"{ApiBaseUrl}/batch-predict",
                    content
                );

                response.EnsureSuccessStatusCode();

                var responseContent = await response.Content.ReadAsAsync<BatchPredictionResponse>();
                return responseContent;
            }
            catch (Exception ex)
            {
                throw new Exception("Toplu tahmin yapılamadı.", ex);
            }
        }

        /// <summary>
        /// API'nin kullandığı özellikleri al
        /// </summary>
        public async Task<FeaturesResponse> GetFeaturesAsync()
        {
            try
            {
                var response = await _httpClient.GetAsync($"{ApiBaseUrl}/features");
                response.EnsureSuccessStatusCode();

                var content = await response.Content.ReadAsAsync<FeaturesResponse>();
                return content;
            }
            catch (Exception ex)
            {
                throw new Exception("Özellikler alınamadı.", ex);
            }
        }

        /// <summary>
        /// API hakkında detaylı bilgi al
        /// </summary>
        public async Task<ApiInfoResponse> GetApiInfoAsync()
        {
            try
            {
                var response = await _httpClient.GetAsync($"{ApiBaseUrl}/api-info");
                response.EnsureSuccessStatusCode();

                var content = await response.Content.ReadAsAsync<ApiInfoResponse>();
                return content;
            }
            catch (Exception ex)
            {
                throw new Exception("API bilgisi alınamadı.", ex);
            }
        }
    }

    #region Request Models

    /// <summary>
    /// Hasta veri talebinde gönderilen veriler
    /// </summary>
    public class PatientDataRequest
    {
        [JsonPropertyName("age")]
        public float Age { get; set; }

        [JsonPropertyName("sex")]
        public int Sex { get; set; } // 0=Erkek, 1=Kadın

        [JsonPropertyName("ethnicity")]
        public int Ethnicity { get; set; } // 0=Beyaz, 1=Afrika, 2=Asya, 3=Diğer

        [JsonPropertyName("education_level")]
        public int EducationLevel { get; set; }

        [JsonPropertyName("bmi")]
        public float Bmi { get; set; }

        [JsonPropertyName("smoking")]
        public int Smoking { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("alcohol_consumption")]
        public float AlcoholConsumption { get; set; }

        [JsonPropertyName("physical_activity")]
        public float PhysicalActivity { get; set; }

        [JsonPropertyName("diet_quality")]
        public float DietQuality { get; set; }

        [JsonPropertyName("sleep_quality")]
        public float SleepQuality { get; set; }

        [JsonPropertyName("family_history_alzheimers")]
        public int FamilyHistoryAlzheimers { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("cardiovascular_disease")]
        public int CardiovascularDisease { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("diabetes")]
        public int Diabetes { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("depression")]
        public int Depression { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("head_injury")]
        public int HeadInjury { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("hypertension")]
        public int Hypertension { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("systolic_bp")]
        public float SystolicBp { get; set; }

        [JsonPropertyName("diastolic_bp")]
        public float DiastolicBp { get; set; }

        [JsonPropertyName("total_cholesterol")]
        public float TotalCholesterol { get; set; }

        [JsonPropertyName("ldl_cholesterol")]
        public float LdlCholesterol { get; set; }

        [JsonPropertyName("hdl_cholesterol")]
        public float HdlCholesterol { get; set; }

        [JsonPropertyName("triglycerides")]
        public float Triglycerides { get; set; }

        [JsonPropertyName("mmse_score")]
        public float MmseScore { get; set; }

        [JsonPropertyName("functional_assessment_score")]
        public float FunctionalAssessmentScore { get; set; }

        [JsonPropertyName("memory_complaints")]
        public int MemoryComplaints { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("behavioral_problems")]
        public int BehavioralProblems { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("adl_score")]
        public float AdlScore { get; set; }

        [JsonPropertyName("confusion")]
        public int Confusion { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("disorientation")]
        public int Disorientation { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("personality_changes")]
        public int PersonalityChanges { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("difficulty_completing_tasks")]
        public int DifficultyCompletingTasks { get; set; } // 0=Hayır, 1=Evet

        [JsonPropertyName("forgetfulness")]
        public int Forgetfulness { get; set; } // 0=Hayır, 1=Evet
    }

    #endregion

    #region Response Models

    /// <summary>
    /// Tahmin sonucu yanıtı
    /// </summary>
    public class PredictionResponse
    {
        [JsonPropertyName("prediction")]
        public int Prediction { get; set; } // 0=Sağlıklı, 1=Alzheimer

        [JsonPropertyName("confidence")]
        public float Confidence { get; set; }

        [JsonPropertyName("risk_level")]
        public string RiskLevel { get; set; }

        [JsonPropertyName("details")]
        public PredictionDetails Details { get; set; }
    }

    public class PredictionDetails
    {
        [JsonPropertyName("alzheimer_probability")]
        public float Alzheimersrobablility { get; set; }

        [JsonPropertyName("healthy_probability")]
        public float HealthyProbability { get; set; }

        [JsonPropertyName("age_group")]
        public string AgeGroup { get; set; }

        [JsonPropertyName("bmi_category")]
        public string BmiCategory { get; set; }

        [JsonPropertyName("risk_factors")]
        public RiskFactors RiskFactors { get; set; }
    }

    public class RiskFactors
    {
        [JsonPropertyName("family_history")]
        public bool FamilyHistory { get; set; }

        [JsonPropertyName("cardiovascular_disease")]
        public bool CardiovascularDisease { get; set; }

        [JsonPropertyName("diabetes")]
        public bool Diabetes { get; set; }

        [JsonPropertyName("depression")]
        public bool Depression { get; set; }

        [JsonPropertyName("head_injury")]
        public bool HeadInjury { get; set; }

        [JsonPropertyName("hypertension")]
        public bool Hypertension { get; set; }

        [JsonPropertyName("memory_complaints")]
        public bool MemoryComplaints { get; set; }

        [JsonPropertyName("cognitive_decline")]
        public bool CognitiveDeclne { get; set; }

        [JsonPropertyName("total_risk_factors")]
        public int TotalRiskFactors { get; set; }
    }

    /// <summary>
    /// Toplu tahmin yanıtı
    /// </summary>
    public class BatchPredictionResponse
    {
        [JsonPropertyName("predictions")]
        public List<PredictionResponse> Predictions { get; set; }

        [JsonPropertyName("total_predictions")]
        public int TotalPredictions { get; set; }
    }

    /// <summary>
    /// Sağlık kontrolü yanıtı
    /// </summary>
    public class HealthCheckResponse
    {
        [JsonPropertyName("status")]
        public string Status { get; set; }

        [JsonPropertyName("message")]
        public string Message { get; set; }

        [JsonPropertyName("model_loaded")]
        public bool ModelLoaded { get; set; }

        [JsonPropertyName("features_count")]
        public int FeaturesCount { get; set; }
    }

    /// <summary>
    /// Özellikler yanıtı
    /// </summary>
    public class FeaturesResponse
    {
        [JsonPropertyName("features")]
        public List<string> Features { get; set; }

        [JsonPropertyName("count")]
        public int Count { get; set; }
    }

    /// <summary>
    /// API bilgisi yanıtı
    /// </summary>
    public class ApiInfoResponse
    {
        [JsonPropertyName("name")]
        public string Name { get; set; }

        [JsonPropertyName("version")]
        public string Version { get; set; }

        [JsonPropertyName("description")]
        public string Description { get; set; }

        [JsonPropertyName("author")]
        public string Author { get; set; }
    }

    #endregion
}

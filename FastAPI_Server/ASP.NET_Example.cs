/*
 * ASP.NET Core Uygulamasında Alzheimer API'sini Kullanma Örneği
 * 
 * Bu dosya, ASP.NET Core projesinde FastAPI'yi tükemek için örnek kodları içerir.
 * 
 * Kullanım:
 * 1. Bu dosyaları ASP.NET Core projenize kopyalayın
 * 2. Startup.cs veya Program.cs'de HttpClient'ı DI'ye kaydedin
 * 3. Controller veya Service'lerde AlzheimersApiService'i inject edin
 */

using System;
using System.Collections.Generic;
using System.Linq;
using System.Net.Http;
using System.Text.Json;
using System.Text.Json.Serialization;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Logging;

namespace AlzheimersWebApi.Controllers
{
    /// <summary>
    /// Alzheimer Tahmin API'si ile iletişim kuran Controller
    /// </summary>
    [ApiController]
    [Route("api/[controller]")]
    public class PredictionController : ControllerBase
    {
        private readonly AlzheimersApiService _apiService;
        private readonly ILogger<PredictionController> _logger;

        public PredictionController(
            AlzheimersApiService apiService,
            ILogger<PredictionController> logger)
        {
            _apiService = apiService;
            _logger = logger;
        }

        /// <summary>
        /// Hasta bilgisine göre Alzheimer tahmini yap
        /// </summary>
        [HttpPost("predict")]
        public async Task<ActionResult<PredictionResultDto>> Predict(
            [FromBody] PatientDataDto patientData)
        {
            try
            {
                _logger.LogInformation("Tahmin isteği alındı");

                var patientRequest = new PatientDataRequest
                {
                    Age = patientData.Age,
                    Sex = patientData.Sex,
                    Ethnicity = patientData.Ethnicity,
                    EducationLevel = patientData.EducationLevel,
                    Bmi = patientData.Bmi,
                    Smoking = patientData.Smoking,
                    AlcoholConsumption = patientData.AlcoholConsumption,
                    PhysicalActivity = patientData.PhysicalActivity,
                    DietQuality = patientData.DietQuality,
                    SleepQuality = patientData.SleepQuality,
                    FamilyHistoryAlzheimers = patientData.FamilyHistoryAlzheimers,
                    CardiovascularDisease = patientData.CardiovascularDisease,
                    Diabetes = patientData.Diabetes,
                    Depression = patientData.Depression,
                    HeadInjury = patientData.HeadInjury,
                    Hypertension = patientData.Hypertension,
                    SystolicBp = patientData.SystolicBp,
                    DiastolicBp = patientData.DiastolicBp,
                    TotalCholesterol = patientData.TotalCholesterol,
                    LdlCholesterol = patientData.LdlCholesterol,
                    HdlCholesterol = patientData.HdlCholesterol,
                    Triglycerides = patientData.Triglycerides,
                    MmseScore = patientData.MmseScore,
                    FunctionalAssessmentScore = patientData.FunctionalAssessmentScore,
                    MemoryComplaints = patientData.MemoryComplaints,
                    BehavioralProblems = patientData.BehavioralProblems,
                    AdlScore = patientData.AdlScore,
                    Confusion = patientData.Confusion,
                    Disorientation = patientData.Disorientation,
                    PersonalityChanges = patientData.PersonalityChanges,
                    DifficultyCompletingTasks = patientData.DifficultyCompletingTasks,
                    Forgetfulness = patientData.Forgetfulness
                };

                var result = await _apiService.PredictAsync(patientRequest);

                return Ok(new PredictionResultDto
                {
                    Prediction = result.Prediction,
                    Confidence = result.Confidence,
                    RiskLevel = result.RiskLevel,
                    Details = result.Details,
                    PredictionText = result.Prediction == 1 
                        ? "Alzheimer Hastalığı Tespit Edildi" 
                        : "Sağlıklı",
                    Timestamp = DateTime.UtcNow
                });
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Tahmin sırasında hata oluştu");
                return BadRequest(new { error = ex.Message });
            }
        }

        /// <summary>
        /// Birden fazla hasta için toplu tahmin yap
        /// </summary>
        [HttpPost("batch-predict")]
        public async Task<ActionResult<BatchPredictionResultDto>> BatchPredict(
            [FromBody] List<PatientDataDto> patientsData)
        {
            try
            {
                _logger.LogInformation($"{patientsData.Count} hasta için toplu tahmin başlatıldı");

                var patientRequests = patientsData.Select(p => new PatientDataRequest
                {
                    Age = p.Age,
                    Sex = p.Sex,
                    Ethnicity = p.Ethnicity,
                    EducationLevel = p.EducationLevel,
                    Bmi = p.Bmi,
                    Smoking = p.Smoking,
                    AlcoholConsumption = p.AlcoholConsumption,
                    PhysicalActivity = p.PhysicalActivity,
                    DietQuality = p.DietQuality,
                    SleepQuality = p.SleepQuality,
                    FamilyHistoryAlzheimers = p.FamilyHistoryAlzheimers,
                    CardiovascularDisease = p.CardiovascularDisease,
                    Diabetes = p.Diabetes,
                    Depression = p.Depression,
                    HeadInjury = p.HeadInjury,
                    Hypertension = p.Hypertension,
                    SystolicBp = p.SystolicBp,
                    DiastolicBp = p.DiastolicBp,
                    TotalCholesterol = p.TotalCholesterol,
                    LdlCholesterol = p.LdlCholesterol,
                    HdlCholesterol = p.HdlCholesterol,
                    Triglycerides = p.Triglycerides,
                    MmseScore = p.MmseScore,
                    FunctionalAssessmentScore = p.FunctionalAssessmentScore,
                    MemoryComplaints = p.MemoryComplaints,
                    BehavioralProblems = p.BehavioralProblems,
                    AdlScore = p.AdlScore,
                    Confusion = p.Confusion,
                    Disorientation = p.Disorientation,
                    PersonalityChanges = p.PersonalityChanges,
                    DifficultyCompletingTasks = p.DifficultyCompletingTasks,
                    Forgetfulness = p.Forgetfulness
                }).ToList();

                var result = await _apiService.BatchPredictAsync(patientRequests);

                return Ok(new BatchPredictionResultDto
                {
                    Predictions = result.Predictions
                        .Select(p => new PredictionResultDto
                        {
                            Prediction = p.Prediction,
                            Confidence = p.Confidence,
                            RiskLevel = p.RiskLevel,
                            Details = p.Details,
                            PredictionText = p.Prediction == 1 
                                ? "Alzheimer Hastalığı" 
                                : "Sağlıklı",
                            Timestamp = DateTime.UtcNow
                        })
                        .ToList(),
                    TotalPredictions = result.TotalPredictions
                });
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Toplu tahmin sırasında hata oluştu");
                return BadRequest(new { error = ex.Message });
            }
        }

        /// <summary>
        /// API sağlık durumunu kontrol et
        /// </summary>
        [HttpGet("health")]
        public async Task<ActionResult<object>> Health()
        {
            try
            {
                var health = await _apiService.HealthCheckAsync();
                return Ok(health);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Sağlık kontrolü sırasında hata oluştu");
                return StatusCode(503, new { error = "API sağlık kontrolü başarısız" });
            }
        }
    }

    // ========================================
    // REQUEST DTOs
    // ========================================

    public class PatientDataDto
    {
        public float Age { get; set; }
        public int Sex { get; set; }
        public int Ethnicity { get; set; }
        public int EducationLevel { get; set; }
        public float Bmi { get; set; }
        public int Smoking { get; set; }
        public float AlcoholConsumption { get; set; }
        public float PhysicalActivity { get; set; }
        public float DietQuality { get; set; }
        public float SleepQuality { get; set; }
        public int FamilyHistoryAlzheimers { get; set; }
        public int CardiovascularDisease { get; set; }
        public int Diabetes { get; set; }
        public int Depression { get; set; }
        public int HeadInjury { get; set; }
        public int Hypertension { get; set; }
        public float SystolicBp { get; set; }
        public float DiastolicBp { get; set; }
        public float TotalCholesterol { get; set; }
        public float LdlCholesterol { get; set; }
        public float HdlCholesterol { get; set; }
        public float Triglycerides { get; set; }
        public float MmseScore { get; set; }
        public float FunctionalAssessmentScore { get; set; }
        public int MemoryComplaints { get; set; }
        public int BehavioralProblems { get; set; }
        public float AdlScore { get; set; }
        public int Confusion { get; set; }
        public int Disorientation { get; set; }
        public int PersonalityChanges { get; set; }
        public int DifficultyCompletingTasks { get; set; }
        public int Forgetfulness { get; set; }
    }

    // ========================================
    // RESPONSE DTOs
    // ========================================

    public class PredictionResultDto
    {
        public int Prediction { get; set; }
        public float Confidence { get; set; }
        public string RiskLevel { get; set; }
        public string PredictionText { get; set; }
        public object Details { get; set; }
        public DateTime Timestamp { get; set; }
    }

    public class BatchPredictionResultDto
    {
        public List<PredictionResultDto> Predictions { get; set; }
        public int TotalPredictions { get; set; }
    }

    public class HealthCheckDto
    {
        public string Status { get; set; }
        public string Message { get; set; }
        public bool ModelLoaded { get; set; }
    }
}

/*
 * STARTUP.CS / PROGRAM.CS KONFIGÜRASYONU
 * 
 * Startup.cs (ASP.NET Core < 6.0):
 * 
    public void ConfigureServices(IServiceCollection services)
    {
        services.AddHttpClient<AlzheimersApiService>()
            .ConfigureHttpClient(client =>
            {
                client.BaseAddress = new Uri("http://localhost:8000");
                client.Timeout = TimeSpan.FromSeconds(30);
            });
        
        services.AddControllers();
        services.AddCors(options =>
        {
            options.AddPolicy("AllowAll",
                builder =>
                {
                    builder.AllowAnyOrigin()
                           .AllowAnyMethod()
                           .AllowAnyHeader();
                });
        });
    }

    public void Configure(IApplicationBuilder app, IWebHostEnvironment env)
    {
        app.UseCors("AllowAll");
        app.UseRouting();
        app.UseEndpoints(endpoints =>
        {
            endpoints.MapControllers();
        });
    }
 * 
 * Program.cs (ASP.NET Core >= 6.0):
 * 
    var builder = WebApplication.CreateBuilder(args);

    builder.Services.AddHttpClient<AlzheimersApiService>()
        .ConfigureHttpClient(client =>
        {
            client.BaseAddress = new Uri("http://localhost:8000");
            client.Timeout = TimeSpan.FromSeconds(30);
        });

    builder.Services.AddControllers();
    builder.Services.AddCors(options =>
    {
        options.AddPolicy("AllowAll",
            builder =>
            {
                builder.AllowAnyOrigin()
                       .AllowAnyMethod()
                       .AllowAnyHeader();
            });
    });

    var app = builder.Build();

    app.UseCors("AllowAll");
    app.MapControllers();
    app.Run();
 * 
 */

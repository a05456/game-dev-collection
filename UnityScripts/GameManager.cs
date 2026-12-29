using UnityEngine;
using UnityEngine.UI;
using UnityEngine.SceneManagement;

public class GameManager : MonoBehaviour
{
    public static GameManager Instance;
    
    [Header("UI Elements")]
    public Text scoreText;
    public Text waveText;
    public Text killsText;
    public GameObject gameOverPanel;
    public Text finalScoreText;
    
    [Header("Game Stats")]
    public int score = 0;
    public int wave = 1;
    public int kills = 0;
    public int highScore = 0;
    
    [Header("Settings")]
    public bool pauseOnGameOver = true;
    
    private bool isGameOver = false;

    void Awake()
    {
        // Singleton pattern
        if (Instance == null)
        {
            Instance = this;
        }
        else
        {
            Destroy(gameObject);
            return;
        }
        
        // Load high score
        highScore = PlayerPrefs.GetInt("HighScore", 0);
    }

    void Start()
    {
        if (gameOverPanel != null)
        {
            gameOverPanel.SetActive(false);
        }
        
        UpdateUI();
    }

    void Update()
    {
        // Pause game
        if (Input.GetKeyDown(KeyCode.Escape) && !isGameOver)
        {
            TogglePause();
        }
    }

    public void AddScore(int points)
    {
        score += points;
        
        // Check high score
        if (score > highScore)
        {
            highScore = score;
            PlayerPrefs.SetInt("HighScore", highScore);
            PlayerPrefs.Save();
        }
        
        UpdateUI();
    }

    public void AddKill()
    {
        kills++;
        AddScore(10);
    }

    public void NextWave()
    {
        wave++;
        UpdateUI();
        
        // Bonus for completing wave
        AddScore(wave * 50);
    }

    void UpdateUI()
    {
        if (scoreText != null)
            scoreText.text = "SCORE: " + score.ToString("D6");
        
        if (waveText != null)
            waveText.text = "WAVE: " + wave;
            
        if (killsText != null)
            killsText.text = "KILLS: " + kills;
    }

    public void GameOver()
    {
        if (isGameOver) return;
        
        isGameOver = true;
        
        Debug.Log("GAME OVER! Final Score: " + score);
        
        if (gameOverPanel != null)
        {
            gameOverPanel.SetActive(true);
            
            if (finalScoreText != null)
            {
                finalScoreText.text = string.Format(
                    "FINAL SCORE: {0}\n" +
                    "WAVE REACHED: {1}\n" +
                    "TOTAL KILLS: {2}\n" +
                    "HIGH SCORE: {3}",
                    score, wave, kills, highScore
                );
            }
        }
        
        if (pauseOnGameOver)
        {
            Time.timeScale = 0f;
        }
        
        // Sound
        AudioManager.Instance?.Stop("Music");
        AudioManager.Instance?.Play("GameOver");
    }

    public void RestartGame()
    {
        Time.timeScale = 1f;
        SceneManager.LoadScene(SceneManager.GetActiveScene().name);
    }

    public void QuitGame()
    {
        #if UNITY_EDITOR
            UnityEditor.EditorApplication.isPlaying = false;
        #else
            Application.Quit();
        #endif
    }

    public void LoadMainMenu()
    {
        Time.timeScale = 1f;
        SceneManager.LoadScene("MainMenu");
    }

    private bool isPaused = false;
    
    public void TogglePause()
    {
        isPaused = !isPaused;
        Time.timeScale = isPaused ? 0f : 1f;
        
        // Show/hide pause menu here
        Debug.Log(isPaused ? "Game Paused" : "Game Resumed");
    }

    // Utility methods
    public bool IsGameOver()
    {
        return isGameOver;
    }

    public void ResetStats()
    {
        score = 0;
        wave = 1;
        kills = 0;
        isGameOver = false;
        UpdateUI();
    }

    // Debug
    void OnGUI()
    {
        if (Application.isEditor && !isGameOver)
        {
            GUI.Label(new Rect(10, 50, 300, 20), "Score: " + score);
            GUI.Label(new Rect(10, 70, 300, 20), "Wave: " + wave);
            GUI.Label(new Rect(10, 90, 300, 20), "Kills: " + kills);
            GUI.Label(new Rect(10, 110, 300, 20), "High Score: " + highScore);
        }
    }
}

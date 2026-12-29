# 🎮 Unity - מדריך התחלה מלא

## 📥 שלב 1: הורדה והתקנה

### א. הורד Unity Hub (מומלץ)
Unity Hub זה מנהל הגרסאות של Unity - מאפשר לך לנהל פרויקטים וגרסאות בקלות.

**אפשרות 1 - דרך אתר Unity (Windows/Linux):**
1. גש ל: https://unity.com/download
2. לחץ על **"Download Unity Hub"**
3. התקן את הקובץ שהורדת

**אפשרות 2 - Linux דרך Terminal:**
```bash
# הורד Unity Hub
wget https://public-cdn.cloud.unity3d.com/hub/prod/UnityHub.AppImage

# הפוך לניתן להרצה
chmod +x UnityHub.AppImage

# הרץ
./UnityHub.AppImage
```

### ב. התקן Unity Editor
1. פתח Unity Hub
2. לחץ על **"Installs"** בצד
3. לחץ **"Install Editor"**
4. בחר את הגרסה האחרונה (2022 LTS מומלץ)
5. בחר modules:
   - ✅ **Windows Build Support** (אם אתה על Linux)
   - ✅ **Linux Build Support** (אם אתה על Windows)
   - ✅ **WebGL Build Support** (למשחקים בדפדפן)
   - ✅ **Documentation** (תיעוד)

**זה ייקח בערך 10-20 דקות להוריד ולהתקין**

---

## 🚀 שלב 2: יצירת הפרויקט הראשון

### א. צור פרויקט חדש:
1. ב-Unity Hub לחץ **"Projects"**
2. לחץ **"New Project"**
3. בחר **"2D Core"** או **"3D Core"** (תלוי מה אתה רוצה)
4. תן שם למשחק: `MyFirstGame`
5. בחר מיקום לשמירה
6. לחץ **"Create Project"**

### ב. ממשק Unity - הכרת הסביבה:

```
┌─────────────────────────────────────────────────────────┐
│  Hierarchy (רשימת אובייקטים)  │  Scene View (עריכה) │
│                                │                        │
│  - Main Camera                 │   [תצוגת המשחק כאן]   │
│  - Directional Light           │                        │
│  - Player                      │                        │
│                                │                        │
├────────────────────────────────┼────────────────────────┤
│  Project (קבצים)               │  Inspector (מאפיינים) │
│                                │                        │
│  - Assets/                     │  Transform:            │
│    - Scenes/                   │    Position: 0,0,0     │
│    - Scripts/                  │    Rotation: 0,0,0     │
│    - Sprites/                  │    Scale: 1,1,1        │
└────────────────────────────────┴────────────────────────┘
```

**חלונות חשובים:**
- **Hierarchy** - כל האובייקטים בסצנה
- **Scene** - מקום עריכת המשחק
- **Game** - תצוגת המשחק כשרצים אותו
- **Inspector** - מאפייני האובייקט הנבחר
- **Project** - כל הקבצים של הפרויקט
- **Console** - שגיאות והודעות

---

## 🎯 שלב 3: פרויקט ראשון - משחק ירי 2D פשוט

אני אכין לך פרויקט Unity מלא שאתה תוכל לייבא!

### סקריפטים שתצטרך:

#### 1. **PlayerController.cs** - שליטה בשחקן
```csharp
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    [Header("Movement")]
    public float moveSpeed = 5f;
    
    [Header("Shooting")]
    public GameObject bulletPrefab;
    public Transform firePoint;
    public float fireRate = 0.5f;
    private float nextFireTime;
    
    private Rigidbody2D rb;
    private Vector2 movement;
    private Vector2 mousePos;
    private Camera mainCamera;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
        mainCamera = Camera.main;
    }

    void Update()
    {
        // Input
        movement.x = Input.GetAxisRaw("Horizontal");
        movement.y = Input.GetAxisRaw("Vertical");
        
        // Mouse position
        mousePos = mainCamera.ScreenToWorldPoint(Input.mousePosition);
        
        // Shooting
        if (Input.GetButton("Fire1") && Time.time >= nextFireTime)
        {
            Shoot();
            nextFireTime = Time.time + fireRate;
        }
    }

    void FixedUpdate()
    {
        // Movement
        rb.MovePosition(rb.position + movement * moveSpeed * Time.fixedDeltaTime);
        
        // Rotation toward mouse
        Vector2 lookDir = mousePos - rb.position;
        float angle = Mathf.Atan2(lookDir.y, lookDir.x) * Mathf.Rad2Deg - 90f;
        rb.rotation = angle;
    }

    void Shoot()
    {
        Instantiate(bulletPrefab, firePoint.position, firePoint.rotation);
    }
}
```

#### 2. **Bullet.cs** - התנהגות כדור
```csharp
using UnityEngine;

public class Bullet : MonoBehaviour
{
    public float speed = 20f;
    public int damage = 25;
    public float lifetime = 3f;
    
    private Rigidbody2D rb;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
        rb.velocity = transform.up * speed;
        Destroy(gameObject, lifetime);
    }

    void OnTriggerEnter2D(Collider2D other)
    {
        if (other.CompareTag("Enemy"))
        {
            Enemy enemy = other.GetComponent<Enemy>();
            if (enemy != null)
            {
                enemy.TakeDamage(damage);
            }
            Destroy(gameObject);
        }
    }
}
```

#### 3. **Enemy.cs** - אויב פשוט
```csharp
using UnityEngine;

public class Enemy : MonoBehaviour
{
    [Header("Stats")]
    public int maxHealth = 100;
    private int currentHealth;
    
    [Header("Movement")]
    public float moveSpeed = 3f;
    private Transform player;
    
    [Header("Combat")]
    public int damage = 10;
    public float attackRange = 1.5f;
    public float attackCooldown = 1f;
    private float nextAttackTime;
    
    private Rigidbody2D rb;

    void Start()
    {
        currentHealth = maxHealth;
        rb = GetComponent<Rigidbody2D>();
        player = GameObject.FindGameObjectWithTag("Player")?.transform;
    }

    void Update()
    {
        if (player == null) return;
        
        // Move toward player
        Vector2 direction = (player.position - transform.position).normalized;
        rb.velocity = direction * moveSpeed;
        
        // Attack if in range
        float distance = Vector2.Distance(transform.position, player.position);
        if (distance <= attackRange && Time.time >= nextAttackTime)
        {
            Attack();
            nextAttackTime = Time.time + attackCooldown;
        }
    }

    void Attack()
    {
        PlayerHealth playerHealth = player.GetComponent<PlayerHealth>();
        if (playerHealth != null)
        {
            playerHealth.TakeDamage(damage);
        }
    }

    public void TakeDamage(int damage)
    {
        currentHealth -= damage;
        
        if (currentHealth <= 0)
        {
            Die();
        }
    }

    void Die()
    {
        // Add score, particles, etc.
        Destroy(gameObject);
    }
}
```

#### 4. **PlayerHealth.cs** - בריאות שחקן
```csharp
using UnityEngine;
using UnityEngine.UI;

public class PlayerHealth : MonoBehaviour
{
    [Header("Health")]
    public int maxHealth = 100;
    private int currentHealth;
    
    [Header("UI")]
    public Slider healthBar;
    
    void Start()
    {
        currentHealth = maxHealth;
        UpdateHealthBar();
    }

    public void TakeDamage(int damage)
    {
        currentHealth -= damage;
        currentHealth = Mathf.Max(currentHealth, 0);
        UpdateHealthBar();
        
        if (currentHealth <= 0)
        {
            Die();
        }
    }

    public void Heal(int amount)
    {
        currentHealth += amount;
        currentHealth = Mathf.Min(currentHealth, maxHealth);
        UpdateHealthBar();
    }

    void UpdateHealthBar()
    {
        if (healthBar != null)
        {
            healthBar.value = (float)currentHealth / maxHealth;
        }
    }

    void Die()
    {
        Debug.Log("Player Died!");
        // Game over logic here
    }
}
```

#### 5. **EnemySpawner.cs** - מייצר אויבים
```csharp
using UnityEngine;

public class EnemySpawner : MonoBehaviour
{
    [Header("Spawning")]
    public GameObject enemyPrefab;
    public float spawnRate = 2f;
    public float spawnDistance = 10f;
    
    private float nextSpawnTime;
    private Transform player;

    void Start()
    {
        player = GameObject.FindGameObjectWithTag("Player")?.transform;
    }

    void Update()
    {
        if (Time.time >= nextSpawnTime)
        {
            SpawnEnemy();
            nextSpawnTime = Time.time + spawnRate;
        }
    }

    void SpawnEnemy()
    {
        if (player == null) return;
        
        // Random position around player
        Vector2 randomDir = Random.insideUnitCircle.normalized;
        Vector2 spawnPos = (Vector2)player.position + randomDir * spawnDistance;
        
        Instantiate(enemyPrefab, spawnPos, Quaternion.identity);
    }
}
```

#### 6. **GameManager.cs** - ניהול משחק
```csharp
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.SceneManagement;

public class GameManager : MonoBehaviour
{
    public static GameManager Instance;
    
    [Header("UI")]
    public Text scoreText;
    public Text waveText;
    public GameObject gameOverPanel;
    
    [Header("Game Stats")]
    public int score = 0;
    public int wave = 1;
    
    void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
        }
        else
        {
            Destroy(gameObject);
        }
    }

    void Start()
    {
        UpdateUI();
    }

    public void AddScore(int points)
    {
        score += points;
        UpdateUI();
    }

    public void NextWave()
    {
        wave++;
        UpdateUI();
    }

    void UpdateUI()
    {
        if (scoreText != null)
            scoreText.text = "Score: " + score;
        
        if (waveText != null)
            waveText.text = "Wave: " + wave;
    }

    public void GameOver()
    {
        if (gameOverPanel != null)
        {
            gameOverPanel.SetActive(true);
        }
        Time.timeScale = 0f; // Pause game
    }

    public void RestartGame()
    {
        Time.timeScale = 1f;
        SceneManager.LoadScene(SceneManager.GetActiveScene().name);
    }

    public void QuitGame()
    {
        Application.Quit();
    }
}
```

---

## 📦 שלב 4: הרכבת המשחק ב-Unity

### צעדים:

1. **צור תיקיות:**
   - לחצן ימני ב-Project → Create → Folder
   - צור: `Scripts`, `Prefabs`, `Sprites`

2. **הוסף סקריפטים:**
   - לחצן ימני ב-Scripts → Create → C# Script
   - העתק את הקוד לכל סקריפט
   - שים לב שהשם של הקובץ זהה לשם ה-class!

3. **צור את השחקן:**
   - Hierarchy → לחצן ימני → 2D Object → Sprite → Square
   - שנה שם ל-`Player`
   - הוסף tag "Player" (Inspector → Tag → Player)
   - Add Component → Rigidbody 2D (שנה Gravity Scale ל-0)
   - Add Component → Circle Collider 2D
   - Add Component → Player Controller (הסקריפט שלך)
   - Add Component → Player Health

4. **צור FirePoint:**
   - לחצן ימני על Player ב-Hierarchy → Create Empty
   - שנה שם ל-`FirePoint`
   - שים אותו מעט מעל השחקן (Y: 0.5)

5. **צור Bullet Prefab:**
   - Hierarchy → 2D Object → Sprite → Circle
   - שנה שם ל-`Bullet`
   - קנה אותו לגודל קטן (Scale: 0.3, 0.3, 1)
   - Add Component → Rigidbody 2D (Gravity: 0)
   - Add Component → Circle Collider 2D (Is Trigger: ✓)
   - Add Component → Bullet (הסקריפט)
   - גרור אותו מה-Hierarchy ל-Prefabs (יוצר prefab)
   - מחק אותו מה-Hierarchy

6. **חבר ב-PlayerController:**
   - בחר את Player
   - ב-Inspector תחת Player Controller:
     - גרור את Bullet prefab ל-Bullet Prefab
     - גרור את FirePoint ל-Fire Point

7. **צור אויב:**
   - כמו Bullet, צור Enemy prefab
   - הוסף Enemy.cs
   - צור prefab

8. **צור Spawner:**
   - Hierarchy → Create Empty → שנה שם ל-GameManager
   - Add Component → Enemy Spawner
   - Add Component → Game Manager

9. **הוסף UI:**
   - Hierarchy → UI → Canvas
   - הוסף Text לניקוד
   - חבר ב-GameManager

---

## ▶️ שלב 5: הרצה ובדיקה

1. לחץ על כפתור **Play** (▶️) למעלה
2. תשחק במשחק!
3. לחץ שוב כדי לעצור

---

## 🏗️ שלב 6: בניית EXE

1. File → Build Settings
2. Add Open Scenes
3. בחר Platform: **Windows** / **Linux**
4. לחץ **Switch Platform**
5. לחץ **Build**
6. בחר תיקייה ושם
7. ✅ קיבלת EXE!

---

## 🎓 למידה נוספת

**מקורות מומלצים:**
- 📺 **Brackeys** - https://www.youtube.com/c/Brackeys
- 📺 **CodeMonkey** - https://www.youtube.com/c/CodeMonkeyUnity
- 📚 Unity Learn - https://learn.unity.com
- 📖 Unity Manual - https://docs.unity3d.com

**פרויקטים מומלצים:**
1. Flappy Bird clone
2. 2D Platformer
3. Top-down shooter (מה שיצרנו!)
4. 3D FPS
5. Puzzle game

---

## 💡 טיפים חשובים

✅ **שמור כל הזמן** (Ctrl+S)
✅ **השתמש ב-Prefabs** לאובייקטים שחוזרים
✅ **תכנן לפני שאתה בונה**
✅ **התחל פשוט** ושדרג בהדרגה
✅ **השתמש ב-Asset Store** לגרפיקה וסאונד

---

## 🚀 הבא?

אחרי שתתקין Unity ותיצור פרויקט, אני יכול:
1. ✅ ליצור לך פרויקט Unity מלא מוכן להורדה
2. ✅ להסביר איך לעשות משחק 3D
3. ✅ להוסיף אפקטים מטורפים (particles, shaders)
4. ✅ ללמד אותך אנימציות
5. ✅ ליצור AI מתקדם לאויבים

**בהצלחה! 🎮**

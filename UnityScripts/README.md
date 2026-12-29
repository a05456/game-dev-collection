# 🎮 Unity Scripts Collection - Ready to Use!

## 📂 מה כלול כאן

כל הסקריפטים מוכנים לשימוש ב-Unity. פשוט העתק אותם לתיקיית `Assets/Scripts` בפרויקט Unity שלך!

### ✅ סקריפטים כלולים:

1. **PlayerController.cs** - שליטה מלאה בשחקן
   - תנועה עם WASD/חצים
   - ירי לכיוון העכבר
   - תמיכה באפקטים
   - החלפת נשקים

2. **Bullet.cs** - כדור עם פיזיקה
   - תנועה מהירה
   - זיהוי התנגשויות
   - נזק לאויבים
   - הרס אוטומטי

3. **Enemy.cs** - אויב חכם
   - מעקב אחרי השחקן
   - תקיפה במרחק קרוב
   - מערכת בריאות
   - זריקת ניקוד בהרס

4. **PlayerHealth.cs** - בריאות שחקן
   - מערכת HP
   - עדכון UI אוטומטי
   - מוות ו-Game Over
   - ריפוי

5. **EnemySpawner.cs** - יוצר אויבים
   - הופעה אוטומטית
   - מיקום אקראי מסביב לשחקן
   - שליטה בקצב ההופעה

6. **GameManager.cs** - ניהול המשחק
   - Singleton pattern
   - ניקוד וגלים
   - Game Over
   - Restart

7. **CameraShake.cs** - רעידת מצלמה
   - Singleton
   - אפקט רעידה בירי/פגיעה
   - מותאם אישית

8. **ParallaxBackground.cs** - רקע פרלקס
   - אשליית עומק
   - רקע נע
   - קל להתקנה

9. **AudioManager.cs** - מנהל סאונד
   - Singleton
   - סאונד אפקטים
   - מוזיקת רקע
   - שליטה בווליום

---

## 🚀 התקנה מהירה

### שלב 1: העתק קבצים
```bash
# מתיקייה זו
cp *.cs /path/to/your/UnityProject/Assets/Scripts/
```

### שלב 2: ב-Unity
1. פתח את Unity
2. המתן לקומפילציה (מספר שניות)
3. הסקריפטים מוכנים לשימוש!

---

## 🎯 איך להשתמש

### הקמת שחקן:

1. **צור GameObject:**
   - Hierarchy → 2D Object → Sprite → Square
   - שם: `Player`
   - Tag: `Player`

2. **הוסף Components:**
   ```
   - Rigidbody2D (Gravity Scale: 0, Freeze Rotation Z: ✓)
   - Circle Collider 2D
   - PlayerController (סקריפט)
   - PlayerHealth (סקריפט)
   ```

3. **צור FirePoint:**
   - לחצן ימני על Player → Create Empty
   - שם: `FirePoint`
   - Position: (0, 0.5, 0)

4. **חבר ב-Inspector:**
   - גרור `FirePoint` ל-Fire Point בסקריפט
   - גרור `BulletPrefab` (לאחר יצירתו) ל-Bullet Prefab

---

### יצירת Bullet Prefab:

1. **צור Bullet:**
   - Hierarchy → 2D Object → Sprite → Circle
   - שם: `Bullet`
   - Scale: (0.3, 0.3, 1)
   - Color: צהוב/כחול

2. **הוסף Components:**
   ```
   - Rigidbody2D (Gravity: 0, Continuous Detection)
   - Circle Collider 2D (Is Trigger: ✓)
   - Bullet (סקריפט)
   ```

3. **צור Prefab:**
   - גרור את Bullet מ-Hierarchy ל-Project/Prefabs
   - מחק מה-Hierarchy

---

### יצירת Enemy Prefab:

1. **צור Enemy:**
   - 2D Object → Sprite → Square
   - שם: `Enemy`
   - Tag: `Enemy`
   - Color: אדום

2. **הוסף Components:**
   ```
   - Rigidbody2D (Gravity: 0, Freeze Rotation Z: ✓)
   - Circle Collider 2D
   - Enemy (סקריפט)
   ```

3. **צור Prefab**
   - גרור ל-Prefabs
   - מחק מה-Scene

---

### הגדרת GameManager:

1. **צור Empty GameObject:**
   - Hierarchy → Create Empty
   - שם: `GameManager`

2. **הוסף Components:**
   ```
   - GameManager (סקריפט)
   - EnemySpawner (סקריפט)
   - AudioManager (סקריפט)
   ```

3. **חבר ב-EnemySpawner:**
   - גרור `EnemyPrefab` ל-Enemy Prefab

---

### UI Setup:

1. **צור Canvas:**
   - Hierarchy → UI → Canvas

2. **הוסף Text לניקוד:**
   - לחצן ימני על Canvas → UI → Text
   - שם: `ScoreText`
   - Anchor: Top Left
   - Text: "Score: 0"

3. **הוסף Health Bar:**
   - UI → Slider
   - שם: `HealthBar`
   - Anchor: Top Right
   - הסר Handle
   - צבע Fill: אדום לירוק

4. **חבר ל-GameManager:**
   - גרור ScoreText ל-Score Text
   - גרור WaveText ל-Wave Text (אם יש)

5. **חבר ל-PlayerHealth:**
   - בחר Player
   - גרור HealthBar ל-Health Bar בסקריפט

---

## 🎨 אפקטים נוספים (אופציונלי)

### Camera Shake:
1. בחר Main Camera
2. Add Component → Camera Shake

### Parallax Background:
1. צור Sprite לרקע
2. Add Component → Parallax Background
3. שנה Parallax Effect (0.5 = איטי, 1 = רגיל)

### Particle Effects:
1. לחצן ימני → Effects → Particle System
2. התאם צבע, גודל, מהירות
3. חבר ל-Player Controller (Thruster Effect)

---

## 🎵 הוספת סאונד

### צעדים:
1. ייבא קבצי אודיו (MP3, WAV, OGG) ל-Assets
2. בחר GameManager
3. ב-AudioManager:
   - הגדל את Sounds Array
   - תן שם (למשל: "Shoot")
   - גרור את AudioClip
   - שנה Volume/Pitch

### שימוש בקוד:
```csharp
AudioManager.Instance.Play("Shoot");
```

---

## 🏗️ Build Settings

### Windows EXE:
1. File → Build Settings
2. Platform: Windows
3. Architecture: x86_64
4. Click "Build"

### WebGL (לדפדפן):
1. Platform: WebGL
2. Build
3. העלה לשרת / itch.io

---

## 🐛 פתרון בעיות נפוצות

### "NullReferenceException"
- ✅ וודא שכל הפרמטרים ב-Inspector מחוברים
- ✅ בדוק שיש Tags נכונים (Player, Enemy)

### "השחקן לא זז"
- ✅ Rigidbody2D Gravity Scale = 0
- ✅ Input System חדש או ישן? (אנחנו משתמשים בישן)

### "אויבים לא מופיעים"
- ✅ EnemyPrefab מחובר ב-EnemySpawner
- ✅ SpawnDistance גדול מספיק
- ✅ Player Tag קיים

### "אין סאונד"
- ✅ AudioListener על המצלמה
- ✅ Volume לא 0
- ✅ קבצי אודיו imported נכון

---

## 📚 מה הלאה?

### שיפורים אפשריים:
- ✅ **פאוור-אפים** - אנרגיה, מהירות, נשקים
- ✅ **סוגי אויבים** - מהיר, איטי, מפציץ
- ✅ **בוסים** - עם בריאות גבוהה ודפוסי תקיפה
- ✅ **רמות/שלבים** - Scene Management
- ✅ **תפריט ראשי** - Main Menu Scene
- ✅ **שמירת שיאים** - PlayerPrefs
- ✅ **מולטיפלייר** - Netcode / Mirror

### משאבים ללמידה:
- 📺 Brackeys (YouTube)
- 📺 CodeMonkey (YouTube)
- 📚 Unity Learn Platform
- 🎮 Unity Asset Store (גרפיקה וסאונד חינמיים!)

---

## 💡 טיפים מקצועיים

1. **שמור prefabs** - כל דבר שחוזר צריך להיות prefab
2. **השתמש ב-Layers** - להתנגשויות מדויקות
3. **Object Pooling** - לביצועים טובים עם הרבה אובייקטים
4. **תכנן את המשחק** - קודם על נייר, אחר כך Unity
5. **גרסה קודם, יופי אחר כך** - Gameplay > Graphics

---

🎮 **בהצלחה במסע ה-Unity שלך!**

נוצר עם ❤️ על ידי Kiro AI

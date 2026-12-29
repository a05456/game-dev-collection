# 🤝 Contributing to Game Dev Collection

תודה שאתה שקול לתרום לפרויקט! 🎮

## 🌟 איך לתרום

### 1. Fork הפרויקט
לחץ על כפתור "Fork" בראש העמוד

### 2. Clone את ה-Fork שלך
```bash
git clone https://github.com/YOUR_USERNAME/game-dev-collection.git
cd game-dev-collection
```

### 3. צור Branch חדש
```bash
git checkout -b feature/amazing-feature
```

**שמות Branch מומלצים:**
- `feature/new-game` - משחק חדש
- `fix/bug-description` - תיקון באג
- `docs/update-tutorial` - עדכון תיעוד
- `improvement/better-ai` - שיפור קוד קיים

### 4. עשה את השינויים שלך

**קוד טוב:**
- ✅ מתועד עם הערות
- ✅ עובד ללא שגיאות
- ✅ עוקב אחרי המוסכמות של הפרויקט
- ✅ נבדק לפני commit

### 5. Commit השינויים
```bash
git add .
git commit -m "✨ Add amazing feature"
```

**מוסכמות Commit:**
- ✨ `:sparkles:` - פיצ'ר חדש
- 🐛 `:bug:` - תיקון באג
- 📚 `:books:` - תיעוד
- 🎨 `:art:` - שיפור UI/סגנון
- ⚡ `:zap:` - שיפור ביצועים
- 🔧 `:wrench:` - שינוי הגדרות
- 🚀 `:rocket:` - deployment

### 6. Push ל-GitHub
```bash
git push origin feature/amazing-feature
```

### 7. פתח Pull Request
לך ל-GitHub ופתח Pull Request!

---

## 📝 מה אפשר לתרום?

### 🎮 משחקים חדשים
- משחקי HTML5
- משחקי Python
- Unity projects
- סקריפטים חדשים

### 📚 תיעוד
- מדריכים חדשים
- תרגום לשפות נוספות
- הסברים מפורטים
- דוגמאות קוד

### 🐛 תיקוני באגים
- תיקון שגיאות
- שיפור ביצועים
- תאימות דפדפנים

### 🎨 שיפורים
- גרפיקה טובה יותר
- אפקטים מתקדמים
- UI/UX improvements

---

## ✅ Guidelines

### קוד

**Python:**
```python
# טוב ✅
def shoot_bullet(position, angle):
    """
    יורה כדור במיקום ובזווית נתונים
    
    Args:
        position: tuple (x, y) של המיקום
        angle: float זווית בדרגות
    """
    bullet = Bullet(position, angle)
    bullets.append(bullet)
```

**JavaScript:**
```javascript
// טוב ✅
function spawnEnemy() {
    // Create enemy at random position
    const x = Math.random() * canvas.width;
    const y = Math.random() * canvas.height;
    enemies.push(new Enemy(x, y));
}
```

**C# (Unity):**
```csharp
// טוב ✅
public class PlayerController : MonoBehaviour
{
    [Header("Movement")]
    public float moveSpeed = 5f;
    
    // Update is called once per frame
    void Update()
    {
        HandleMovement();
    }
}
```

### תיעוד

- כתוב בעברית או אנגלית
- הוסף דוגמאות קוד
- הוסף screenshots אם רלוונטי
- עדכן את INDEX.md אם מוסיף משהו גדול

### Testing

לפני Pull Request:
- ✅ המשחק עובד
- ✅ אין שגיאות ב-console
- ✅ הקוד קומפל בהצלחה
- ✅ התיעוד מעודכן

---

## 🎯 רעיונות לפרויקטים

**קל:**
- [ ] הוסף נשק חדש
- [ ] צור אויב עם תנועה שונה
- [ ] שנה צבעים ונושא
- [ ] הוסף אפקטי סאונד

**בינוני:**
- [ ] מערכת פאוור-אפים
- [ ] בוס עם דפוסי תקיפה
- [ ] מערכת achievements
- [ ] תפריט ראשי מתקדם

**מתקדם:**
- [ ] מולטיפלייר
- [ ] מפות דינמיות
- [ ] AI מתקדם
- [ ] Mobile support

---

## 💬 שאלות?

- 📧 פתח Issue
- 💬 Discussion ב-GitHub
- 📖 קרא את המדריכים

---

## 🏆 תורמים

תודה לכל התורמים! 🙏

<!-- ALL-CONTRIBUTORS-LIST:START -->
<!-- הרשימה תתעדכן אוטומטית -->
<!-- ALL-CONTRIBUTORS-LIST:END -->

---

**תודה שאתה עוזר לשפר את הפרויקט! 🎮🚀**

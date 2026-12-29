using UnityEngine;
using UnityEngine.UI;

public class PlayerHealth : MonoBehaviour
{
    [Header("Health")]
    public int maxHealth = 100;
    private int currentHealth;
    
    [Header("UI")]
    public Slider healthBar;
    public Text healthText;
    
    [Header("Effects")]
    public GameObject damageEffect;
    private SpriteRenderer spriteRenderer;
    private Color originalColor;
    
    [Header("Invulnerability")]
    public float invulnerabilityDuration = 1f;
    private float invulnerabilityTimer = 0f;
    private bool isInvulnerable = false;

    void Start()
    {
        currentHealth = maxHealth;
        spriteRenderer = GetComponent<SpriteRenderer>();
        
        if (spriteRenderer != null)
        {
            originalColor = spriteRenderer.color;
        }
        
        UpdateHealthBar();
    }

    void Update()
    {
        // Invulnerability timer
        if (isInvulnerable)
        {
            invulnerabilityTimer -= Time.deltaTime;
            
            // Flashing effect
            if (spriteRenderer != null)
            {
                float alpha = Mathf.PingPong(Time.time * 10, 1);
                Color flashColor = originalColor;
                flashColor.a = alpha;
                spriteRenderer.color = flashColor;
            }
            
            if (invulnerabilityTimer <= 0)
            {
                isInvulnerable = false;
                if (spriteRenderer != null)
                {
                    spriteRenderer.color = originalColor;
                }
            }
        }
    }

    public void TakeDamage(int damage)
    {
        if (isInvulnerable)
            return;
            
        currentHealth -= damage;
        currentHealth = Mathf.Max(currentHealth, 0);
        UpdateHealthBar();
        
        // Start invulnerability
        isInvulnerable = true;
        invulnerabilityTimer = invulnerabilityDuration;
        
        // Damage effect
        if (damageEffect != null)
        {
            Instantiate(damageEffect, transform.position, Quaternion.identity);
        }
        
        // Screen shake
        CameraShake.Instance?.Shake(0.2f, 0.3f);
        
        // Sound
        AudioManager.Instance?.Play("PlayerHit");
        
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
        
        // Sound
        AudioManager.Instance?.Play("Heal");
    }

    void UpdateHealthBar()
    {
        if (healthBar != null)
        {
            healthBar.value = (float)currentHealth / maxHealth;
        }
        
        if (healthText != null)
        {
            healthText.text = currentHealth + " / " + maxHealth;
        }
    }

    void Die()
    {
        Debug.Log("Player Died!");
        
        // Game over
        if (GameManager.Instance != null)
        {
            GameManager.Instance.GameOver();
        }
        
        // Sound
        AudioManager.Instance?.Play("PlayerDeath");
        
        // Disable player
        gameObject.SetActive(false);
    }

    // For debugging
    void OnGUI()
    {
        if (Application.isEditor)
        {
            GUI.Label(new Rect(10, 10, 200, 20), "Health: " + currentHealth + "/" + maxHealth);
            if (isInvulnerable)
            {
                GUI.Label(new Rect(10, 30, 200, 20), "INVULNERABLE");
            }
        }
    }
}

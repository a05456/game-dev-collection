using UnityEngine;

public class Enemy : MonoBehaviour
{
    [Header("Stats")]
    public int maxHealth = 100;
    private int currentHealth;
    public int scoreValue = 10;
    
    [Header("Movement")]
    public float moveSpeed = 3f;
    private Transform player;
    
    [Header("Combat")]
    public int damage = 10;
    public float attackRange = 1.5f;
    public float attackCooldown = 1f;
    private float nextAttackTime;
    
    [Header("Effects")]
    public GameObject deathEffect;
    public GameObject damageEffect;
    
    private Rigidbody2D rb;
    private SpriteRenderer spriteRenderer;
    private Color originalColor;

    void Start()
    {
        currentHealth = maxHealth;
        rb = GetComponent<Rigidbody2D>();
        spriteRenderer = GetComponent<SpriteRenderer>();
        
        if (spriteRenderer != null)
        {
            originalColor = spriteRenderer.color;
        }
        
        player = GameObject.FindGameObjectWithTag("Player")?.transform;
        
        if (player == null)
        {
            Debug.LogWarning("Player not found! Make sure player has 'Player' tag.");
        }
    }

    void Update()
    {
        if (player == null) return;
        
        // Move toward player
        Vector2 direction = (player.position - transform.position).normalized;
        rb.velocity = direction * moveSpeed;
        
        // Rotate to face player
        float angle = Mathf.Atan2(direction.y, direction.x) * Mathf.Rad2Deg - 90f;
        transform.rotation = Quaternion.Euler(0, 0, angle);
        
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
            
            // Visual feedback
            if (spriteRenderer != null)
            {
                spriteRenderer.color = Color.red;
                Invoke("ResetColor", 0.1f);
            }
        }
    }

    public void TakeDamage(int damage)
    {
        currentHealth -= damage;
        
        // Damage flash
        if (spriteRenderer != null)
        {
            spriteRenderer.color = Color.white;
            Invoke("ResetColor", 0.1f);
        }
        
        // Damage effect
        if (damageEffect != null)
        {
            Instantiate(damageEffect, transform.position, Quaternion.identity);
        }
        
        // Screen shake
        CameraShake.Instance?.Shake(0.1f, 0.1f);
        
        if (currentHealth <= 0)
        {
            Die();
        }
    }

    void Die()
    {
        // Add score
        if (GameManager.Instance != null)
        {
            GameManager.Instance.AddScore(scoreValue);
        }
        
        // Death effect
        if (deathEffect != null)
        {
            Instantiate(deathEffect, transform.position, Quaternion.identity);
        }
        
        // Screen shake
        CameraShake.Instance?.Shake(0.2f, 0.2f);
        
        // Sound
        AudioManager.Instance?.Play("EnemyDeath");
        
        Destroy(gameObject);
    }

    void ResetColor()
    {
        if (spriteRenderer != null)
        {
            spriteRenderer.color = originalColor;
        }
    }

    void OnDrawGizmosSelected()
    {
        // Draw attack range in editor
        Gizmos.color = Color.red;
        Gizmos.DrawWireSphere(transform.position, attackRange);
    }
}

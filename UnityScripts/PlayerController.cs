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
    
    [Header("Effects")]
    public ParticleSystem thrusterEffect;
    
    private Rigidbody2D rb;
    private Vector2 movement;
    private Vector2 mousePos;
    private Camera mainCamera;
    private Animator animator;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
        mainCamera = Camera.main;
        animator = GetComponent<Animator>();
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
        
        // Weapon switching
        if (Input.GetKeyDown(KeyCode.Alpha1))
        {
            // Switch to weapon 1
        }
        if (Input.GetKeyDown(KeyCode.Alpha2))
        {
            // Switch to weapon 2
        }
    }

    void FixedUpdate()
    {
        // Movement with normalized direction
        Vector2 normalizedMovement = movement.normalized;
        rb.MovePosition(rb.position + normalizedMovement * moveSpeed * Time.fixedDeltaTime);
        
        // Rotation toward mouse
        Vector2 lookDir = mousePos - rb.position;
        float angle = Mathf.Atan2(lookDir.y, lookDir.x) * Mathf.Rad2Deg - 90f;
        rb.rotation = angle;
        
        // Thruster effect
        if (thrusterEffect != null)
        {
            if (movement.magnitude > 0.1f)
            {
                if (!thrusterEffect.isPlaying)
                    thrusterEffect.Play();
            }
            else
            {
                if (thrusterEffect.isPlaying)
                    thrusterEffect.Stop();
            }
        }
    }

    void Shoot()
    {
        if (bulletPrefab != null && firePoint != null)
        {
            GameObject bullet = Instantiate(bulletPrefab, firePoint.position, firePoint.rotation);
            
            // Screen shake
            CameraShake.Instance?.Shake(0.1f, 0.1f);
        }
    }

    void OnCollisionEnter2D(Collision2D collision)
    {
        if (collision.gameObject.CompareTag("Enemy"))
        {
            // Take damage
            PlayerHealth health = GetComponent<PlayerHealth>();
            if (health != null)
            {
                health.TakeDamage(10);
            }
        }
    }
}

using UnityEngine;

public class EnemySpawner : MonoBehaviour
{
    [Header("Spawning")]
    public GameObject enemyPrefab;
    public float spawnRate = 2f;
    public float spawnDistance = 10f;
    public int maxEnemies = 10;
    
    [Header("Wave System")]
    public bool useWaves = false;
    public int enemiesPerWave = 10;
    private int enemiesSpawned = 0;
    private int currentWave = 0;
    
    [Header("Difficulty Scaling")]
    public float spawnRateDecreasePerWave = 0.1f;
    public float minSpawnRate = 0.5f;
    
    private float nextSpawnTime;
    private Transform player;
    private int activeEnemies = 0;

    void Start()
    {
        player = GameObject.FindGameObjectWithTag("Player")?.transform;
        
        if (player == null)
        {
            Debug.LogError("Player not found! Spawner disabled.");
            enabled = false;
            return;
        }
        
        if (enemyPrefab == null)
        {
            Debug.LogError("Enemy Prefab not assigned! Spawner disabled.");
            enabled = false;
            return;
        }
    }

    void Update()
    {
        if (player == null) return;
        
        // Count active enemies
        activeEnemies = GameObject.FindGameObjectsWithTag("Enemy").Length;
        
        if (useWaves)
        {
            UpdateWaveMode();
        }
        else
        {
            UpdateContinuousMode();
        }
    }

    void UpdateContinuousMode()
    {
        if (Time.time >= nextSpawnTime && activeEnemies < maxEnemies)
        {
            SpawnEnemy();
            nextSpawnTime = Time.time + spawnRate;
        }
    }

    void UpdateWaveMode()
    {
        if (enemiesSpawned < enemiesPerWave)
        {
            if (Time.time >= nextSpawnTime)
            {
                SpawnEnemy();
                enemiesSpawned++;
                nextSpawnTime = Time.time + spawnRate;
            }
        }
        else
        {
            // Check if wave is complete
            if (activeEnemies == 0)
            {
                StartNextWave();
            }
        }
    }

    void SpawnEnemy()
    {
        if (player == null) return;
        
        // Random position around player
        Vector2 randomDir = Random.insideUnitCircle.normalized;
        Vector2 spawnPos = (Vector2)player.position + randomDir * spawnDistance;
        
        // Make sure spawn is on screen but not visible
        Vector3 viewportPoint = Camera.main.WorldToViewportPoint(spawnPos);
        if (viewportPoint.x > 0.1f && viewportPoint.x < 0.9f && 
            viewportPoint.y > 0.1f && viewportPoint.y < 0.9f)
        {
            // Too close to center, push further
            spawnPos += randomDir * 5f;
        }
        
        GameObject enemy = Instantiate(enemyPrefab, spawnPos, Quaternion.identity);
        
        // Optional: Make enemies stronger over time
        Enemy enemyScript = enemy.GetComponent<Enemy>();
        if (enemyScript != null && useWaves)
        {
            enemyScript.maxHealth += currentWave * 10;
            enemyScript.moveSpeed += currentWave * 0.2f;
            enemyScript.scoreValue += currentWave * 5;
        }
    }

    void StartNextWave()
    {
        currentWave++;
        enemiesSpawned = 0;
        
        // Increase difficulty
        spawnRate = Mathf.Max(minSpawnRate, spawnRate - spawnRateDecreasePerWave);
        enemiesPerWave += 2;
        
        // Notify GameManager
        if (GameManager.Instance != null)
        {
            GameManager.Instance.NextWave();
        }
        
        Debug.Log("Wave " + currentWave + " started! Spawn rate: " + spawnRate);
    }

    // Manual spawn (for boss fights, etc.)
    public void SpawnEnemyAt(Vector2 position)
    {
        Instantiate(enemyPrefab, position, Quaternion.identity);
    }

    // Clear all enemies
    public void ClearAllEnemies()
    {
        GameObject[] enemies = GameObject.FindGameObjectsWithTag("Enemy");
        foreach (GameObject enemy in enemies)
        {
            Destroy(enemy);
        }
    }

    void OnDrawGizmos()
    {
        // Draw spawn radius in editor
        if (player != null)
        {
            Gizmos.color = Color.yellow;
            Gizmos.DrawWireSphere(player.position, spawnDistance);
        }
    }
}

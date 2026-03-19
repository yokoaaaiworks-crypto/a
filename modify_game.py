import re

with open("index.html", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update SUBJECT_CATALOG
text = text.replace(
    'const SUBJECT_CATALOG = [',
    '''const SUBJECT_CATALOG = [
      { key: "math", name: "数学", credits: 2 },
      { key: "english", name: "英語", credits: 2 },
      { key: "science", name: "理科", credits: 2 },
      { key: "history", name: "歴史", credits: 1 },
      { key: "japanese", name: "国語", credits: 1 },
      { key: "geography", name: "地理", credits: 1 },
      { key: "it", name: "情報", credits: 1 },
      { key: "art", name: "美術", credits: 1 },
      { key: "pe", name: "体育", credits: 1 }
    ];
/*'''
)
text = text.replace(
    '      { key: "pe", name: "体育" }\n    ]',
    '*/'
)

# 2. Update TILE and THEME for GYM
text = text.replace('CAFETERIA: 4,\n      HALL: 5', 'CAFETERIA: 4,\n      HALL: 5,\n      GYM: 6')
text = text.replace('cafeteria: "#f6e3cd",\n        hall: "#f8edf1"', 'cafeteria: "#f6e3cd",\n        hall: "#f8edf1",\n        gym: "#e2d2bb"')

# 3. Update DifficultyConfig with targetCredits
text = text.replace('itemCount: 5', 'targetCredits: 6').replace('itemCount: 9', 'targetCredits: 12') 
# Normal is 5, Easy is 5. We want 8 for normal, 6 for easy, 12 for hard.
text = re.sub(r'key:\s*"normal",\s*targetCredits:\s*6', 'key: "normal",\n        targetCredits: 8', text)

# 4. InputManager Add shift
text = text.replace('this.keys = { w: false, a: false, s: false, d: false };', 'this.keys = { w: false, a: false, s: false, d: false, shift: false };')

# 5. TileMap randomize and Gym
buildGridOriginal = '''        const classroomNorth = { x1: edgePad + 6, y1: edgePad + 6, x2: edgePad + 6 + wingW, y2: edgePad + 6 + wingH };
        const classroomSouth = { x1: edgePad + 6, y1: this.rows - edgePad - wingH - 8, x2: edgePad + 6 + wingW, y2: this.rows - edgePad - 8 };
        const lectureHall = { x1: this.cols - edgePad - wingW - 8, y1: edgePad + 6, x2: this.cols - edgePad - 8, y2: edgePad + 6 + wingH };
        const library = { x1: this.cols - edgePad - wingW - 8, y1: cy - 10, x2: this.cols - edgePad - 8, y2: cy + 16 };
        const cafeteria = { x1: this.cols - edgePad - wingW - 8, y1: this.rows - edgePad - wingH - 8, x2: this.cols - edgePad - 8, y2: this.rows - edgePad - 8 };

        carveRect(classroomNorth.x1, classroomNorth.y1, classroomNorth.x2, classroomNorth.y2, TILE.CLASSROOM);
        carveRect(classroomSouth.x1, classroomSouth.y1, classroomSouth.x2, classroomSouth.y2, TILE.CLASSROOM);
        carveRect(lectureHall.x1, lectureHall.y1, lectureHall.x2, lectureHall.y2, TILE.CLASSROOM);
        carveRect(library.x1, library.y1, library.x2, library.y2, TILE.LIBRARY);
        carveRect(cafeteria.x1, cafeteria.y1, cafeteria.x2, cafeteria.y2, TILE.CAFETERIA);'''
        
buildGridNew = '''        const roles = [TILE.LIBRARY, TILE.CAFETERIA, TILE.GYM, TILE.CLASSROOM, TILE.CLASSROOM];
        roles.sort(() => Math.random() - 0.5); // Randomize zones
        const wings = [
          { x1: edgePad + 6, y1: edgePad + 6, x2: edgePad + 6 + wingW, y2: edgePad + 6 + wingH, role: roles[0] },
          { x1: edgePad + 6, y1: this.rows - edgePad - wingH - 8, x2: edgePad + 6 + wingW, y2: this.rows - edgePad - 8, role: roles[1] },
          { x1: this.cols - edgePad - wingW - 8, y1: edgePad + 6, x2: this.cols - edgePad - 8, y2: edgePad + 6 + wingH, role: roles[2] },
          { x1: this.cols - edgePad - wingW - 8, y1: cy - 10, x2: this.cols - edgePad - 8, y2: cy + 16, role: roles[3] },
          { x1: this.cols - edgePad - wingW - 8, y1: this.rows - edgePad - wingH - 8, x2: this.cols - edgePad - 8, y2: this.rows - edgePad - 8, role: roles[4] }
        ];

        const classroomNorth = wings[0];
        const classroomSouth = wings[1];
        const lectureHall = wings[2];
        const library = wings[3];
        const cafeteria = wings[4];
        
        for (const w of wings) carveRect(w.x1, w.y1, w.x2, w.y2, w.role);'''

text = text.replace(buildGridOriginal, buildGridNew)

furnitureOriginal = '''        // Desks, bookshelves and benches (soft maze, easy to navigate)
        for (let x = classroomNorth.x1 + 5; x < classroomNorth.x2 - 4; x += 8) {
          for (let y = classroomNorth.y1 + 5; y < classroomNorth.y2 - 4; y += 8) {
            addFurnitureBlock(x, y, x + 2, y + 1);
          }
        }
        for (let x = classroomSouth.x1 + 5; x < classroomSouth.x2 - 4; x += 8) {
          for (let y = classroomSouth.y1 + 5; y < classroomSouth.y2 - 4; y += 8) {
            addFurnitureBlock(x, y, x + 2, y + 1);
          }
        }
        for (let y = library.y1 + 4; y < library.y2 - 4; y += 6) {
          addFurnitureBlock(library.x1 + 4, y, library.x1 + 5, y + 3);
          addFurnitureBlock(library.x2 - 6, y, library.x2 - 5, y + 3);
        }
        for (let x = cafeteria.x1 + 6; x < cafeteria.x2 - 5; x += 10) {
          addFurnitureBlock(x, cafeteria.y1 + 4, x + 2, cafeteria.y1 + 6);
          addFurnitureBlock(x, cafeteria.y2 - 8, x + 2, cafeteria.y2 - 6);
        }'''

furnitureNew = '''        // Randomize furniture per zone type
        for (const w of wings) {
          if (w.role === TILE.CLASSROOM) {
            for (let x = w.x1 + 5; x < w.x2 - 4; x += 8) {
              for (let y = w.y1 + 5; y < w.y2 - 4; y += 8) addFurnitureBlock(x, y, x + 2, y + 1);
            }
          } else if (w.role === TILE.GYM) {
            for (let x = w.x1 + 5; x < w.x2 - 4; x += 16) {
              for (let y = w.y1 + 5; y < w.y2 - 4; y += 12) addFurnitureBlock(x, y, x + 4, y + 2); // gym equipment
            }
          } else if (w.role === TILE.LIBRARY) {
            for (let y = w.y1 + 4; y < w.y2 - 4; y += 6) {
              addFurnitureBlock(w.x1 + 4, y, w.x1 + 5, y + 3);
              addFurnitureBlock(w.x2 - 6, y, w.x2 - 5, y + 3);
            }
          } else if (w.role === TILE.CAFETERIA) {
            for (let x = w.x1 + 6; x < w.x2 - 5; x += 10) {
              addFurnitureBlock(x, w.y1 + 4, x + 2, w.y1 + 6);
              addFurnitureBlock(x, w.y2 - 8, x + 2, w.y2 - 6);
            }
          }
        }'''

text = text.replace(furnitureOriginal, furnitureNew)

text = text.replace('if (tileId === TILE.CAFETERIA) return THEME.map.cafeteria;', 'if (tileId === TILE.CAFETERIA) return THEME.map.cafeteria;\n        if (tileId === TILE.GYM) return THEME.map.gym;')

gymRender = '''            } else if (tileId === TILE.GYM) {
              ctx.fillStyle = "rgba(100, 150, 100, 0.08)";
              ctx.fillRect(sx, sy, this.tileSize, this.tileSize);
              if (y % 4 === 0) {
                ctx.fillStyle = "rgba(140, 100, 70, 0.25)";
                ctx.fillRect(sx, sy + 4, this.tileSize, 2);
              }'''
text = text.replace('} else if (tileId === TILE.CORRIDOR) {', gymRender + '\n            } else if (tileId === TILE.CORRIDOR) {')

# 6. Player Stamina
playerConsts = '''        this.stamina = 100;
        this.maxStamina = 100;
        this.healAccumulator = 0;'''
text = text.replace('this.footstepPhase = 0;', 'this.footstepPhase = 0;\n' + playerConsts)

playerUpdateOrig = '''        const v = input.getMoveVector();
        const targetVx = v.x * this.speed * speedBuff;
        const targetVy = v.y * this.speed * speedBuff;'''
playerUpdateNew = '''        const v = input.getMoveVector();
        let currentSpeedBuff = speedBuff;
        if (input.keys.shift && this.stamina > 0 && (v.x !== 0 || v.y !== 0)) {
          this.stamina = Math.max(0, this.stamina - dt * 25);
          currentSpeedBuff *= 1.6;
        } else {
          const drain = (v.x === 0 && v.y === 0) ? 20 : 10;
          this.stamina = Math.min(this.maxStamina, this.stamina + dt * drain);
        }
        
        const targetVx = v.x * this.speed * currentSpeedBuff;
        const targetVy = v.y * this.speed * currentSpeedBuff;'''
text = text.replace(playerUpdateOrig, playerUpdateNew)

text = text.replace('this.hp -= 1;\n        this.invincibleTimer = CONFIG.playerInvincibleSec;\n        return true;', 
'''this.hp -= 1;
        this.invincibleTimer = CONFIG.playerInvincibleSec;
        return true;''')

# 7. Enemy types and Disciplinary Teacher
discEnemy = '''    class DisciplinaryTeacher extends BaseEnemy {
      constructor(startX, startY, baseSpeed) {
        super(startX, startY, baseSpeed * 1.5);
        this.w = 26;
        this.h = 38;
        this.detectionTiles = 20;
        this.burstTimer = 0;
        this.bursting = false;
      }
      update(dt, map, flowField, player) {
        this.burstTimer -= dt;
        if (this.burstTimer <= 0) {
           this.bursting = !this.bursting;
           this.burstTimer = this.bursting ? 1.0 : 2.5; 
        }
        this.speed = this.bursting ? this.baseSpeed * 3.5 : this.baseSpeed * 0.4;
        super.update(dt, map, flowField, player);
      }
      render(ctx, camera) {
        super.render(ctx, camera);
        if (this.bursting) {
            const sx = this.x - camera.x;
            const sy = this.y - camera.y;
            ctx.fillStyle = "rgba(255, 0, 0, 0.3)";
            ctx.fillRect(sx, sy, this.w, this.h);
        }
      }
    }
'''
text = text.replace('class EnemySpawner {', discEnemy + 'class EnemySpawner {')

spawnOrig = '''        if (Math.random() < profile.mentorChance) {
          enemies.push(new MentorEnemy(c.x - 15, c.y - 21, profile.baseMentorSpeed * threat.enemySpeedMultiplier));
        } else {
          enemies.push(new TAEnemy(c.x - 12, c.y - 18, profile.baseTaSpeed * threat.enemySpeedMultiplier));
        }'''
spawnNew = '''        const rnd = Math.random();
        if (rnd < profile.mentorChance) {
          enemies.push(new MentorEnemy(c.x - 15, c.y - 21, profile.baseMentorSpeed * threat.enemySpeedMultiplier));
        } else if (rnd < profile.mentorChance + 0.05) {
          enemies.push(new DisciplinaryTeacher(c.x - 13, c.y - 19, profile.baseMentorSpeed * 0.9 * threat.enemySpeedMultiplier));
        } else {
          enemies.push(new TAEnemy(c.x - 12, c.y - 18, profile.baseTaSpeed * threat.enemySpeedMultiplier));
        }'''
text = text.replace(spawnOrig, spawnNew)

# 8. Items Manager (Credits update)
text = text.replace('class ItemManager {\n      constructor(requiredCount) {\n        this.requiredCount = requiredCount;\n        this.items = [];\n        this.collected = 0;\n      }', 
'''class ItemManager {
      constructor(targetCredits) {
        this.targetCredits = targetCredits;
        this.items = [];
        this.collectedCredits = 0;
      }''')
text = text.replace(
    '        this.targetCredits = targetCredits;',
    '        const resolved = Number(targetCredits);\n        this.targetCredits = Number.isFinite(resolved) && resolved > 0 ? resolved : 6;',
)
text = text.replace('this.collected = 0;\n\n        for (let i = 0; i < this.requiredCount; i += 1) {',
'''this.collectedCredits = 0;
        const spawnCount = Math.max(15, this.targetCredits * 2);
        for (let i = 0; i < spawnCount; i += 1) {''')
text = text.replace('subjectKey: subject.key,\n              label: subject.name\n            });',
'''subjectKey: subject.key,\n              label: subject.name,\n              credits: subject.credits\n            });''')
text = text.replace('item.collected = true;\n            this.collected += 1;\n            if (onCollect) onCollect(item.x + item.w / 2, item.y + item.h / 2, item.subjectKey);',
'''item.collected = true;
            this.collectedCredits += item.credits;
            if (onCollect) onCollect(item.x + item.w / 2, item.y + item.h / 2, item.subjectKey);''')
text = text.replace('allCollected() {\n        return this.collected >= this.requiredCount;\n      }', 
'''allCollected() {
        return this.collectedCredits >= this.targetCredits;
      }''')
text = text.replace('game.items.collected}/${game.items.requiredCount}', 'game.items.collectedCredits}/${game.items.targetCredits}')
text = text.replace(
    'new ItemManager(this.profile.itemCount)',
    'new ItemManager(this.profile.targetCredits ?? this.profile.itemCount ?? 8)',
)
text = text.replace(
    '`取得単位: ${this.items.collected}/${this.items.requiredCount}`',
    '`取得単位: ${this.items.collectedCredits}/${this.items.targetCredits}`',
)

# Diploma objective
text = text.replace('showAtCenter(map) {', '''showRandomly(map) {
        let placed = false;
        while (!placed) {
          const tx = randInt(1, CONFIG.cols - 2);
          const ty = randInt(1, CONFIG.rows - 2);
          if (map.isWalkableTile(tx, ty)) {
            const world = map.worldCenterOfTile(tx, ty);
            this.x = world.x - this.w / 2;
            this.y = world.y - this.h / 2;
            this.visible = true;
            placed = true;
          }
        }
      }
      showAtCenter(map) {''')
text = text.replace('game.diploma.showAtCenter(game.map);', 'game.diploma.showRandomly(game.map);')

# 9. Time Based Difficulty
text = text.replace('''      get spawnInterval() {
        return Math.max(
          this.profile.minSpawnInterval,
          this.profile.baseSpawnInterval - this.level * this.profile.spawnDecayPerLevel
        );
      }

      get enemySpeedMultiplier() {
        const levelBoost = 1 + this.level * this.profile.enemySpeedRatePerLevel;
        const timeBoost = 1 + Math.floor(this.elapsedSec / 30) * 0.05;
        return levelBoost * timeBoost;
      }''', 
'''      get spawnInterval() {
        const levelBoost = Math.floor(this.elapsedSec / 30);
        return Math.max(this.profile.minSpawnInterval, this.profile.baseSpawnInterval * Math.pow(0.95, levelBoost));
      }

      get enemySpeedMultiplier() {
        const levelBoost = Math.floor(this.elapsedSec / 30);
        return 1 + levelBoost * 0.03;
      }''')
      
text = text.replace('return Math.min(this.profile.maxEnemiesCap, this.profile.baseMaxEnemies + this.level);',
'return Math.min(100, this.profile.baseMaxEnemies + Math.floor(this.elapsedSec / 10));')

# 10. Minimap Colors Update
minimapColors = '''        ctx.fillStyle = "#17a56a"; // Item color: vivid green
        for (let i = 0; i < game.items.items.length; i += 1) {
          const item = game.items.items[i];
          if (item.collected) continue;
          const mx = x0 + ((item.x + item.w / 2) / WORLD_W) * mapW;
          const my = y0 + ((item.y + item.h / 2) / WORLD_H) * mapH;
          ctx.fillRect(mx - 1, my - 1, 3, 3);
        }

        ctx.fillStyle = "#d13a34"; // Enemy color: solid red
        for (let i = 0; i < game.enemies.length; i += 1) {
          const enemy = game.enemies[i];
          const mx = x0 + (enemy.centerX / WORLD_W) * mapW;
          const my = y0 + (enemy.centerY / WORLD_H) * mapH;
          ctx.fillStyle = enemy instanceof DisciplinaryTeacher ? "#ff0000" : (enemy.w === 30 ? "#b3003b" : "#d13a34");
          ctx.fillRect(mx - 1, my - 1, 3, 3);
        }

        if (game.diploma.visible) {
          const mx = x0 + ((game.diploma.x + game.diploma.w / 2) / WORLD_W) * mapW;
          const my = y0 + ((game.diploma.y + game.diploma.h / 2) / WORLD_H) * mapH;
          ctx.fillStyle = "#f3b316"; // Goal: solid yellow
          ctx.fillRect(mx - 2, my - 2, 5, 5);
        }

        const px = x0 + (game.player.centerX / WORLD_W) * mapW;
        const py = y0 + (game.player.centerY / WORLD_H) * mapH;
        ctx.fillStyle = "#0c6cff"; // Player: vivid blue
        ctx.fillRect(px - 2, py - 2, 5, 5);'''
        
text = text.replace('''        ctx.fillStyle = "#ffd44f";
        for (let i = 0; i < game.items.items.length; i += 1) {
          const item = game.items.items[i];
          if (item.collected) continue;
          const mx = x0 + ((item.x + item.w / 2) / WORLD_W) * mapW;
          const my = y0 + ((item.y + item.h / 2) / WORLD_H) * mapH;
          ctx.fillRect(mx - 1, my - 1, 3, 3);
        }

        ctx.fillStyle = "#ee5f63";
        for (let i = 0; i < game.enemies.length; i += 1) {
          const enemy = game.enemies[i];
          const mx = x0 + (enemy.centerX / WORLD_W) * mapW;
          const my = y0 + (enemy.centerY / WORLD_H) * mapH;
          ctx.fillRect(mx - 1, my - 1, 3, 3);
        }

        if (game.diploma.visible) {
          const mx = x0 + ((game.diploma.x + game.diploma.w / 2) / WORLD_W) * mapW;
          const my = y0 + ((game.diploma.y + game.diploma.h / 2) / WORLD_H) * mapH;
          ctx.fillStyle = "#c8e88b";
          ctx.fillRect(mx - 2, my - 2, 5, 5);
        }

        const px = x0 + (game.player.centerX / WORLD_W) * mapW;
        const py = y0 + (game.player.centerY / WORLD_H) * mapH;
        ctx.fillStyle = "#57a8ff";
        ctx.fillRect(px - 2, py - 2, 5, 5);''', minimapColors)

# 11. UI and texts (Game End, Stamina, Zone buffs)
text = text.replace('`単位: ${game.items.collectedCredits}/${game.items.targetCredits}`', '`単位: ${game.items.collectedCredits}/${game.items.targetCredits}`')

uiStamina = '''        ctx.font = "16px 'Trebuchet MS', sans-serif";
        ctx.fillText(`単位: ${game.items.collectedCredits}/${game.items.targetCredits}`, 20, 42);
        ctx.fillText(`難易度: ${game.profile.key.toUpperCase()}`, 190, 42);
        
        ctx.fillStyle = "#333";
        ctx.fillRect(20, 64, 100, 8);
        ctx.fillStyle = game.player.stamina > 20 ? "#4caf50" : "#f44336";
        ctx.fillRect(20, 64, game.player.stamina, 8);
        ctx.fillStyle = THEME.ui.panelText;
        ctx.font = "12px 'Trebuchet MS', sans-serif";
        ctx.fillText("STAMINA", 125, 62);

        ctx.font = "16px 'Trebuchet MS', sans-serif";
        ctx.fillText(`生存: ${formatSeconds(game.getElapsedSeconds())}`, 190, 16);'''

text = text.replace('''        ctx.font = "16px 'Trebuchet MS', sans-serif";
        ctx.fillText(`単位: ${game.items.collectedCredits}/${game.items.targetCredits}`, 20, 42);
        ctx.fillText(`難易度: ${game.profile.key.toUpperCase()}  脅威Lv: ${game.threat.level}`, 190, 42);
        ctx.fillText(`生存: ${formatSeconds(game.getElapsedSeconds())}`, 190, 16);''', uiStamina)

text = text.replace('this.resultTitle.textContent = "卒業おめでとう";\n          this.resultSub.textContent = "必要単位を集めて卒業達成!";', 'this.resultTitle.textContent = "Congratulations! You Graduated!";\n          this.resultSub.textContent = "必要単位を集めて卒業達成!";')
text = text.replace('this.resultTitle.textContent = "卒業失敗";\n        this.resultSub.textContent = "先生につかまってしまった...";', 'this.resultTitle.textContent = "Graduation Failed";\n        this.resultSub.textContent = "先生につかまってしまった...";')

# 12. Zones update in PlayingState
playingStateOrig = '''        game.player.update(dt, game.input, game.map, game.playerSpeedBuff);
        const windX = -game.player.vx * 0.2;
        const windY = -game.player.vy * 0.2;'''
playingStateNew = '''        const pTile = game.map.tileFromWorld(game.player.centerX, game.player.centerY);
        const pTileId = game.map.isInside(pTile.tx, pTile.ty) ? game.map.grid[pTile.ty][pTile.tx] : 0;
        
        let zoneSpeedBuff = 1.0;
        if (pTileId === TILE.GYM) zoneSpeedBuff = 1.3;
        
        if (pTileId === TILE.CAFETERIA && game.player.hp < CONFIG.playerMaxHp) {
            game.player.healAccumulator += dt;
            if (game.player.healAccumulator > 3.0) {
                game.player.hp += 1;
                game.player.healAccumulator = 0;
                game.particles.burst(15, 1.2, game.player.centerX - game.camera.x, game.player.centerY - game.camera.y, "petal");
            }
        } else {
            game.player.healAccumulator = 0;
        }
        
        game.player.update(dt, game.input, game.map, game.playerSpeedBuff * zoneSpeedBuff);
        const windX = -game.player.vx * 0.2;
        const windY = -game.player.vy * 0.2;'''
text = text.replace(playingStateOrig, playingStateNew)

enemyEnemyOrig = '''        for (const enemy of game.enemies) {
          enemy.speed = enemy.baseSpeed * game.threat.enemySpeedMultiplier * game.enemySpeedBuff;
          enemy.update(dt, game.map, game.flow, game.player);'''
enemyEnemyNew = '''        for (const enemy of game.enemies) {
          const eTile = game.map.tileFromWorld(enemy.centerX, enemy.centerY);
          const eTileId = game.map.isInside(eTile.tx, eTile.ty) ? game.map.grid[eTile.ty][eTile.tx] : 0;
          const enemyZoneBuff = eTileId === TILE.LIBRARY ? 0.6 : 1.0;
          
          enemy.speed = enemy.baseSpeed * game.threat.enemySpeedMultiplier * game.enemySpeedBuff * enemyZoneBuff;
          enemy.update(dt, game.map, game.flow, game.player);'''
text = text.replace(enemyEnemyOrig, enemyEnemyNew)


# Knockback on damage
kbOrig = '''            if (game.player.takeDamage()) {
              game.damageFlash = 0.22;
              game.particles.burst(9, 0.9, game.player.centerX - game.camera.x, game.player.centerY - game.camera.y, "sparkle");
            }'''
kbNew = '''            if (game.player.takeDamage()) {
              game.damageFlash = 0.22;
              game.particles.burst(20, 1.2, game.player.centerX - game.camera.x, game.player.centerY - game.camera.y, "sparkle");
              const dx = game.player.centerX - enemy.centerX;
              const dy = game.player.centerY - enemy.centerY;
              const dist = Math.hypot(dx, dy) || 1;
              game.player.vx = (dx / dist) * 700;
              game.player.vy = (dy / dist) * 700;
            }'''
text = text.replace(kbOrig, kbNew)

# Game reset to instantiate map on every run
text = text.replace('const start = this.map.worldCenterOfTile(Math.floor(this.map.cols / 2), Math.floor(this.map.rows / 2));', 
'''this.map = new TileMap();
        const start = this.map.worldCenterOfTile(Math.floor(this.map.cols / 2), Math.floor(this.map.rows / 2));''')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(text)

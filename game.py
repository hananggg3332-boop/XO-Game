import pygame # مكتبة الألعاب الأساسية
import sys         # للخروج من البرنامج بشكل نظيف
import numpy as np # للتعامل مع مصفوفة اللعبة (3x3)
import math        # للحسابات الرياضية في خوارزمية الذكاء الاصطناعي
# 1. الإعدادات والألوان (Setup & Colors)
WIDTH, HEIGHT = 300, 450         # عرض النافذة 300 وطولها 450 (تركنا 150 للوحة النتائج)
BG_COLOR = (10, 25, 50)          # لون الخلفية (أزرق ليلي غامق)
LINE_GLOW = (20, 40, 80)         # لون التوهج المحيط بالخطوط
CORE_BLACK = (0, 0, 0)           # لون قلب الخطوط الفاصلة
X_COLOR = (0, 255, 255)          # لون علامة X (سماوي مضيء)
O_COLOR = (200, 200, 200)        # لون علامة O (رمادي فاتح)
BUTTON_COLOR = (46, 204, 113)    # لون زر "إعادة اللعب" (أخضر)
WIN_LINE_COLOR = (255, 215, 0)   # لون خط الفوز (ذهبي)
SCORE_COLOR = (255, 255, 0)      # لون نص النتائج (أصفر)

pygame.init() # بدء تشغيل محرك بايجيم
screen = pygame.display.set_mode((WIDTH, HEIGHT)) # إنشاء نافذة اللعبة بالأبعاد المحددة
pygame.display.set_caption('Tic Tac Toe game')    # وضع عنوان للنافذة

# تعريف الخطوط المستخدمة للنصوص (الرسائل، الأزرار، والنتائج)
font_msg = pygame.font.SysFont('Arial', 40, bold=True)
font_btn = pygame.font.SysFont('Arial', 20, bold=True)
font_score = pygame.font.SysFont('Arial', 18, bold=True)

# متغيرات اللعبة الأساسية
board = np.zeros((3, 3)) # مصفوفة 3 صفوف و 3 أعمدة (0 = فارغ، 1 = أنت، 2 = الكمبيوتر)
game_over = False        # متغير لمعرفة هل انتهى الدور أم لا
winner = None            # لتخزين من هو الفائز (1 أو 2 أو 0 للتعادل)
scores = {'You': 0, 'AI': 0, 'Draw': 0} # قاموس لحفظ عدد مرات الفوز والخسارة

def draw_lines():
    """ترسم شبكة اللعبة مع تأثير التوهج"""
    screen.fill(BG_COLOR) # ملء الخلفية باللون المختار
    for i in range(1, 3):
        pos = i * 100 # كل مربع مساحته 100 بكسل
        # رسم الخطوط الأفقية (خط سميك للتوهج وخط رفيع في المنتصف)
        pygame.draw.line(screen, LINE_GLOW, (0, pos), (300, pos), 14)
        pygame.draw.line(screen, CORE_BLACK, (0, pos), (300, pos), 4)
        # رسم الخطوط الرأسية
        pygame.draw.line(screen, LINE_GLOW, (pos, 0), (pos, 300), 14)
        pygame.draw.line(screen, CORE_BLACK, (pos, 0), (pos, 300), 4)
    
    # رسم خط فاصل بين منطقة اللعب (300x300) ومنطقة العداد أسفلها
    pygame.draw.line(screen, LINE_GLOW, (0, 300), (WIDTH, 300), 10)
    pygame.draw.line(screen, CORE_BLACK, (0, 300), (WIDTH, 300), 2)

def draw_figures():
    """ترسم علامات X و O بناءً على حالة المصفوفة board"""
    for row in range(3):
        for col in range(3):
            if board[row][col] == 1: # إذا كانت الخانة تابعة للاعب (1) ارسم X
                pygame.draw.line(screen, X_COLOR, (col * 100 + 25, row * 100 + 25), (col * 100 + 75, row * 100 + 75), 10)
                pygame.draw.line(screen, X_COLOR, (col * 100 + 75, row * 100 + 25), (col * 100 + 25, row * 100 + 75), 10)
            elif board[row][col] == 2: # إذا كانت الخانة تابعة للكمبيوتر (2) ارسم O
                pygame.draw.circle(screen, O_COLOR, (int(col * 100 + 50), int(row * 100 + 50)), 35, 8)

def draw_winning_line():
    """ترسم خطاً ذهبياً فوق الثلاث خانات الفائزة"""
    for row in range(3): # التحقق من الصفوف
        if board[row][0] == board[row][1] == board[row][2] != 0:
            pygame.draw.line(screen, WIN_LINE_COLOR, (15, row * 100 + 50), (285, row * 100 + 50), 8)
    for col in range(3): # التحقق من الأعمدة
        if board[0][col] == board[1][col] == board[2][col] != 0:
            pygame.draw.line(screen, WIN_LINE_COLOR, (col * 100 + 50, 15), (col * 100 + 50, 285), 8)
    # التحقق من الأقطار (المقص)
    if board[0][0] == board[1][1] == board[2][2] != 0:
        pygame.draw.line(screen, WIN_LINE_COLOR, (20, 20), (280, 280), 8)
    if board[0][2] == board[1][1] == board[2][0] != 0:
        pygame.draw.line(screen, WIN_LINE_COLOR, (280, 20), (20, 280), 8)

def draw_ui():
    """ترسم لوحة النتائج، رسائل الفوز، وزر إعادة اللعب"""
    start_y = 315 # مكان بداية رسم العداد (تحت خط اللعب)
    you_surf = font_score.render(f"YOU: {scores['You']}", True, SCORE_COLOR)
    screen.blit(you_surf, (20, start_y))
    
    ai_surf = font_score.render(f"AI: {scores['AI']}", True, SCORE_COLOR)
    screen.blit(ai_surf, (WIDTH // 2 - ai_surf.get_width() // 2, start_y))
    
    draw_surf = font_score.render(f"DRAW: {scores['Draw']}", True, SCORE_COLOR)
    screen.blit(draw_surf, (WIDTH - draw_surf.get_width() - 20, start_y))

    if game_over: # إذا انتهى الدور، اظهر الرسالة والزر
        msg = "YOU WIN" if winner == 1 else "YOU LOSE" if winner == 2 else "DRAW"
        color = X_COLOR if winner == 1 else (255, 50, 50) if winner == 2 else (255, 255, 255)
        res_surf = font_msg.render(msg, True, color)
        screen.blit(res_surf, (WIDTH//2 - res_surf.get_width()//2, 130))
        
        # رسم زر إعادة اللعب
        btn_rect = pygame.Rect(WIDTH//2 - 70, 380, 140, 45)
        pygame.draw.rect(screen, BUTTON_COLOR, btn_rect, border_radius=12)
        btn_txt = "PLAY AGAIN" if winner != 2 else "TRY AGAIN"
        btn_surf = font_btn.render(btn_txt, True, (255, 255, 255))
        screen.blit(btn_surf, (btn_rect.centerx - btn_surf.get_width()//2, btn_rect.centery - btn_surf.get_height()//2))
        return btn_rect # نرجع مساحة الزر لنعرف هل تم الضغط عليه أم لا
    return None

def check_win(b, p):
    """تتأكد هل اللاعب (p) فاز في المصفوفة (b)؟"""
    for i in range(3): # فحص كل الصفوف والأعمدة
        if all(b[i,:] == p) or all(b[:,i] == p): return True
    # فحص القطرين
    return b[0,0] == b[1,1] == b[2,2] == p or b[0,2] == b[1,1] == b[2,0] == p

def minimax(b, depth, alpha, beta, is_max):
    """خوارزمية المينماكس مع تقنية تقليم ألفا-بيتا (لجعل الكمبيوتر ذكياً جداً)"""
    if check_win(b, 2): return 1  # لو الكمبيوتر فاز نعطي درجة +1
    if check_win(b, 1): return -1 # لو الإنسان فاز نعطي درجة -1
    if not (0 in b): return 0     # لو تعادل نعطي درجة 0
    
    if is_max: # دور الكمبيوتر (يبحث عن أعلى نتيجة)
        best = -math.inf
        for r in range(3):
            for c in range(3):
                if b[r,c] == 0:
                    b[r,c] = 2
                    score = minimax(b, depth+1, alpha, beta, False)
                    b[r,c] = 0
                    best = max(score, best)
                    alpha = max(alpha, best)
                    if beta <= alpha: break # تقليم لتقليل الحسابات
        return best
    else: # دور الإنسان (الكمبيوتر يتوقع أنك ستلعب الأفضل لك أي الأقل له)
        best = math.inf
        for r in range(3):
            for c in range(3):
                if b[r,c] == 0:
                    b[r,c] = 1
                    score = minimax(b, depth+1, alpha, beta, True)
                    b[r,c] = 0
                    best = min(score, best)
                    beta = min(beta, best)
                    if beta <= alpha: break
        return best

def ai_move():
    """تختار أفضل حركة للكمبيوتر بناءً على نتائج خوارزمية minimax"""
    best_s, move = -math.inf, None
    for r in range(3):
        for c in range(3):
            if board[r,c] == 0:
                board[r,c] = 2
                score = minimax(board, 0, -math.inf, math.inf, False)
                board[r,c] = 0
                if score > best_s:
                    best_s, move = score, (r,c)
    if move: board[move[0], move[1]] = 2 # تنفيذ الحركة المختارة

# --- الحلقة الرئيسية (Main Loop) ---
def main():
    global game_over, winner
    clock = pygame.time.Clock()
    draw_lines() # رسم الشبكة لأول مرة
    while True:
        btn_rect = draw_ui() # تحديث واجهة المستخدم وحفظ مكان الزر
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # عند الضغط على علامة إغلاق النافذة
                pygame.quit(); sys.exit()
        
            if event.type == pygame.MOUSEBUTTONDOWN: # عند الضغط بالماوس
                # إذا انتهت اللعبة وضغطت داخل زر إعادة اللعب
                if game_over and btn_rect and btn_rect.collidepoint(event.pos):
                    board.fill(0); game_over = False; winner = None; draw_lines()
                # إذا كانت اللعبة مستمرة والضغط داخل منطقة اللعب (أقل من 300 بكسل طولاً)
                elif not game_over and event.pos[1] < 300:
                    r, c = event.pos[1]//100, event.pos[0]//100 # تحويل مكان الضغط لصف وعمود
                    if board[r,c] == 0: # إذا كان المكان فارغاً
                        board[r,c] = 1 # ضع علامة الإنسان (X)
                        draw_lines(); draw_figures() # حدث الرسم فوراً
                        pygame.display.update()
                    
                        # فحص هل فاز الإنسان أو تعادل؟
                        if check_win(board, 1): 
                            game_over, winner = True, 1
                            scores['You'] += 1
                        elif not (0 in board): 
                            game_over, winner = True, 0
                            scores['Draw'] += 1
                        else: # لو لم تنتهِ اللعبة، حان دور الكمبيوتر
                            ai_move()
                            if check_win(board, 2): # فحص هل فاز الكمبيوتر؟
                                game_over, winner = True, 2
                                scores['AI'] += 1
                            elif not (0 in board): # فحص هل تعادل؟
                                game_over, winner = True, 0
                                scores['Draw'] += 1
                    
                        draw_lines(); draw_figures() # إعادة رسم كل شيء بعد التحركات
                        if game_over: draw_winning_line() # رسم خط الفوز إذا انتهت اللعبة
    
        pygame.display.update() # تحديث الشاشة في كل لفة
        clock.tick(30) # 30 لفة في الثانية كفاية، عشان اللعبة متشغلش المعالج على الآخر


if __name__ == "__main__":
    main()

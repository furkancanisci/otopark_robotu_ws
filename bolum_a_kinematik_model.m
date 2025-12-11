clear; clc; close all;

r = 0.1;  % Tekerlek Yarıçapı (metre)
L = 0.4;  % Tekerlek Açıklığı (metre)

fprintf('--- ROBOT PARAMETRELERİ ---\n');
fprintf('Tekerlek Yarıçapı (r): %.2f m\n', r);
fprintf('Tekerlek Açıklığı (L): %.2f m\n\n', L);

syms w_R w_L real  % w_R: Sağ Tekerlek Açısal Hızı (rad/s), w_L: Sol
syms v w real      % v: Robot Çizgisel Hızı (m/s), w: Robot Açısal Hızı (rad/s)

% Diferansiyel sürüş formülleri:
% v = (r/2) * (w_R + w_L)
% w = (r/L) * (w_R - w_L)

% Matris formunda böyle: [v; w] = J_fwd * [w_R; w_L]
% J_fwd: İleri Kinematik Jakobiyen Matrisi

eqn_v = (r/2) * (w_R + w_L);
eqn_w = (r/L) * (w_R - w_L);

fprintf('--- İLERİ KİNEMATİK DENKLEMLERİ ---\n');
disp('v (Çizgisel Hız) = '); disp(eqn_v);
disp('w (Açısal Hız)   = '); disp(eqn_w);

% Kullanım: [v, w] = forward_kinematics(w_R, w_L)
matlabFunction(eqn_v, eqn_w, 'File', 'forward_kinematics', ...
    'Vars', {w_R, w_L}, 'Outputs', {'v', 'w'});
fprintf('=> "forward_kinematics.m" dosyası oluşturuldu.\n\n');


% Ters kinematik için yukarıdaki denklemleri w_R ve w_L için çözdürüyoruz (solve komutu ile).

eq1 = v == (r/2) * (w_R + w_L);
eq2 = w == (r/L) * (w_R - w_L);

sol = solve([eq1, eq2], [w_R, w_L]);

w_R_sol = sol.w_R;
w_L_sol = sol.w_L;

fprintf('--- TERS KİNEMATİK DENKLEMLERİ ---\n');
disp('w_R (Sağ Tekerlek Hızı) = '); disp(w_R_sol);
disp('w_L (Sol Tekerlek Hızı) = '); disp(w_L_sol);

% Bu denklemleri MATLAB fonksiyonuna çevirip kaydedelim
% Kullanım: [w_R, w_L] = inverse_kinematics(v, w)
matlabFunction(w_R_sol, w_L_sol, 'File', 'inverse_kinematics', ...
    'Vars', {v, w}, 'Outputs', {'w_R', 'w_L'});
fprintf('=> "inverse_kinematics.m" dosyası oluşturuldu.\n\n');

% Basit bir örnekle fonksiyonları test edelim.
% Robot düz gitsin (v=1 m/s, w=0 rad/s)

test_v = 1.0;
test_w = 0.0;

% 1. Ters Kinematik: Tekerlekler ne kadar dönmeli?
[test_wR, test_wL] = inverse_kinematics(test_v, test_w);

fprintf('--- TEST: Düz Hareket (v=1, w=0) ---\n');
fprintf('Gereken Sağ Teker Hızı: %.2f rad/s\n', test_wR);
fprintf('Gereken Sol Teker Hızı: %.2f rad/s\n', test_wL);

% 2. İleri Kinematik: Bu hızlarla robot gerçekten v=1 yapar mı?
[calc_v, calc_w] = forward_kinematics(test_wR, test_wL);
fprintf('Hesaplanan Robot Hızı v: %.2f m/s (Beklenen: 1.0)\n', calc_v);

if abs(calc_v - 1.0) < 1e-6
    fprintf('model doğru!\n');
else
    fprintf('hata var\n');
end
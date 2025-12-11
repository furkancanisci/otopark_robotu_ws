%  Senaryo: Doğrusal -> Nokta Dönüşü -> Yay Çizme (Rampa fonksiyonlu)

clear; clc; close all;


dt = 0.05;              % Zaman adımı (saniye)
T_total = 120;          % Toplam süre (saniye)
time = 0:dt:T_total;    % Zaman vektörü
N = length(time);       % Adım sayısı

% Robot Parametreleri (Bölüm A'dan hatırlatma)
% r = 0.1; L = 0.4; (forward_kinematics fonksiyonu bunları zaten biliyor)

x = zeros(1, N);
y = zeros(1, N);
theta = zeros(1, N);

w_R = zeros(1, N);
w_L = zeros(1, N);


% 0-10sn:   Bekle (0)
% 10-40sn:  Doğrusal Git (İleri) -> w_R=5, w_L=5
% 40-50sn:  Dur ve Bekle
% 50-70sn:  Olduğu Yerde Dön (Point Turn) -> w_R=2, w_L=-2
% 70-80sn:  Dur ve Bekle
% 80-120sn: Yay Çiz (Curve) -> w_R=4, w_L=2 (Sağ daha hızlı, sola döner)

w_R_target = zeros(1, N);
w_L_target = zeros(1, N);

w_R_target(time >= 10 & time < 40) = 5.0;
w_L_target(time >= 10 & time < 40) = 5.0;

w_R_target(time >= 50 & time < 70) = 2.0;
w_L_target(time >= 50 & time < 70) = -2.0;

w_R_target(time >= 80 & time < 120) = 4.0;
w_L_target(time >= 80 & time < 120) = 2.0;


max_accel = 0.8; 

for k = 2:N

    diff_R = w_R_target(k) - w_R(k-1);
    if abs(diff_R) > max_accel * dt
        w_R(k) = w_R(k-1) + sign(diff_R) * max_accel * dt;
    else
        w_R(k) = w_R_target(k);
    end
    
    diff_L = w_L_target(k) - w_L(k-1);
    if abs(diff_L) > max_accel * dt
        w_L(k) = w_L(k-1) + sign(diff_L) * max_accel * dt;
    else
        w_L(k) = w_L_target(k);
    end
end



v_robot = zeros(1, N);
w_robot = zeros(1, N);

for k = 1:N-1

    [v_k, w_k] = forward_kinematics(w_R(k), w_L(k));
    
    v_robot(k) = v_k;
    w_robot(k) = w_k;
    

    theta(k+1) = theta(k) + w_k * dt;
    
    x(k+1) = x(k) + v_k * cos(theta(k)) * dt;
    y(k+1) = y(k) + v_k * sin(theta(k)) * dt;
end

accel_R = [0, diff(w_R)/dt]; 
accel_L = [0, diff(w_L)/dt];


figure('Name', 'Robot Yörüngesi', 'Color', 'white');
plot(x, y, 'b-', 'LineWidth', 2); hold on;
plot(x(1), y(1), 'go', 'MarkerFaceColor', 'g', 'MarkerSize', 10); % Başlangıç
plot(x(end), y(end), 'rs', 'MarkerFaceColor', 'r', 'MarkerSize', 10); % Bitiş
grid on; axis equal;
title('ParkGuard Robot Yörüngesi (X-Y Düzlemi)');
xlabel('X Konumu (m)'); ylabel('Y Konumu (m)');
legend('İzlenen Yol', 'Başlangıç', 'Bitiş');

figure('Name', 'Tekerlek Hızları', 'Color', 'white');
subplot(2,1,1);
plot(time, w_R, 'r', 'LineWidth', 1.5); hold on;
plot(time, w_L, 'b', 'LineWidth', 1.5);
plot(time, w_R_target, 'r--', 'LineWidth', 0.5);
grid on;
title('Tekerlek Açısal Hızları (Ramping Uygulanmış)');
ylabel('Hız (rad/s)'); legend('Sağ Teker (w_R)', 'Sol Teker (w_L)', 'Hedef');

subplot(2,1,2);
plot(time, v_robot, 'k', 'LineWidth', 1.5); hold on;
plot(time, w_robot, 'm', 'LineWidth', 1.5);
grid on;
title('Robot Gövde Hızları');
xlabel('Zaman (s)'); ylabel('Genlik');
legend('Çizgisel Hız v (m/s)', 'Açısal Hız w (rad/s)');

figure('Name', 'Tekerlek İvmeleri', 'Color', 'white');
plot(time, accel_R, 'r', 'LineWidth', 1); hold on;
plot(time, accel_L, 'b', 'LineWidth', 1);
grid on;
title('Tekerlek Açısal İvmeleri');
xlabel('Zaman (s)'); ylabel('İvme (rad/s^2)');
legend('Sağ İvme', 'Sol İvme');
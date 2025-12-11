clear; clc; close all;


S_total = 50;       % Toplam yol uzunluğu (metre)
ds = 0.1;           % Yol çözünürlüğü (adım aralığı)
s = 0:ds:S_total;   % Yol uzunluğu vektörü

a = 0.04; 

kappa = a * s;
theta_path = 0.5 * a * s.^2;

x_path = cumtrapz(s, cos(theta_path));
y_path = cumtrapz(s, sin(theta_path));

fprintf('Klotoid yolu oluşturuldu. Toplam Uzunluk: %.1f m\n', S_total);


% Robotun bu yolu sabit bir çizgisel hızla (v) takip etmesini istiyoruz.
v_const = 0.5;

% Gerekli Açısal Hız (w = v * kappa)
w_req = v_const * kappa; 

% Tekerlek Hızlarını Hesapla
N = length(s);
w_R_cmd = zeros(1, N);
w_L_cmd = zeros(1, N);

for k = 1:N
    % Bölüm A'da oluşturduğumuz ters kinematik fonksiyonunu kullanıyoruz
    [w_R_cmd(k), w_L_cmd(k)] = inverse_kinematics(v_const, w_req(k));
end

figure('Name', 'Klotoid Takibi Animasyonu', 'Color', 'white');

plot(x_path, y_path, 'k--', 'LineWidth', 1.5); hold on;
grid on; axis equal;
title('ParkGuard Robot: Klotoid Takibi');
xlabel('X (m)'); ylabel('Y (m)');

robot_shape = [-0.2, -0.2, 0.3; 0.15, -0.15, 0]; % Robotun yerel koordinatları

h_robot = patch('XData', robot_shape(1,:), 'YData', robot_shape(2,:), ...
                'FaceColor', [1 0.5 0], 'EdgeColor', 'k');

h_trail = plot(x_path(1), y_path(1), 'b-', 'LineWidth', 2);

fprintf('Animasyon başlatılıyor...\n');

step_skip = 5; 

for k = 1:step_skip:N

    cur_x = x_path(k);
    cur_y = y_path(k);
    cur_th = theta_path(k);
    
    R = [cos(cur_th), -sin(cur_th); sin(cur_th), cos(cur_th)];
    rot_shape = R * robot_shape;
    
    set(h_robot, 'XData', rot_shape(1,:) + cur_x, ...
                 'YData', rot_shape(2,:) + cur_y);
    
    set(h_trail, 'XData', x_path(1:k), 'YData', y_path(1:k));
    
    drawnow; 
end
fprintf('Animasyon tamamlandı.\n');

figure('Name', 'Klotoid Kinematik Analizi', 'Color', 'white');

subplot(2,1,1);
plot(s, w_R_cmd, 'r', 'LineWidth', 1.5); hold on;
plot(s, w_L_cmd, 'b', 'LineWidth', 1.5);
grid on;
title('Takip İçin Gereken Tekerlek Hızları');
xlabel('Yol Uzunluğu s (m)'); ylabel('Açısal Hız (rad/s)');
legend('Sağ Teker (w_R)', 'Sol Teker (w_L)');

subplot(2,1,2);
yyaxis left
plot(s, w_req, 'm', 'LineWidth', 1.5);
ylabel('Robot Açısal Hızı w (rad/s)');
yyaxis right
plot(s, kappa, 'k--', 'LineWidth', 1);
ylabel('Eğrilik \kappa (1/m)');
title('Robot Açısal Hızı ve Yol Eğriliği');
xlabel('Yol Uzunluğu s (m)');
legend('Açısal Hız', 'Eğrilik');
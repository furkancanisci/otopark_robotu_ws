clear; clc; close all;

startPose = [0, 0, 0];   
goalPose  = [10, 5, pi];

minTurnRadius = 1.0; 

fprintf('--- YÖRÜNGE PLANLAMA ---\n');
fprintf('Start: [%.1f, %.1f, %.1f]\n', startPose);
fprintf('Goal : [%.1f, %.1f, %.1f]\n', goalPose);
fprintf('Min Dönüş Yarıçapı: %.1f m\n\n', minTurnRadius);

dubinsObj = dubinsConnection('MinTurningRadius', minTurnRadius);

[pathDubins, pathLengthD] = connect(dubinsObj, startPose, goalPose);

fprintf('Dubins Yol Uzunluğu: %.2f m\n', pathLengthD);

rsObj = reedsSheppConnection('MinTurningRadius', minTurnRadius);

[pathRS, pathLengthRS] = connect(rsObj, startPose, goalPose);

fprintf('Reeds-Shepp Yol Uzunluğu: %.2f m\n', pathLengthRS);

v_ref = 0.5;

step_dist = 0.1; 
sample_lengths = 0:step_dist:pathLengthRS;

poses_interp = interpolate(pathRS{1}, sample_lengths);

N = length(poses_interp);
v_cmd = zeros(1, N);
w_cmd = zeros(1, N);
w_R_cmd = zeros(1, N);
w_L_cmd = zeros(1, N);

for k = 1:N-1
   
    dx = poses_interp(k+1, 1) - poses_interp(k, 1);
    dy = poses_interp(k+1, 2) - poses_interp(k, 2);
    
    current_theta = poses_interp(k, 3);
    
    dot_prod = dx * cos(current_theta) + dy * sin(current_theta);
    
    if dot_prod >= 0
        direction = 1;
    else
        direction = -1;
    end
    
    v_cmd(k) = v_ref * direction;
    
    d_theta = poses_interp(k+1, 3) - poses_interp(k, 3);
    
    d_theta = atan2(sin(d_theta), cos(d_theta));
    
    dt_step = step_dist / v_ref;
    w_cmd(k) = d_theta / dt_step;
    
    
    [w_R_cmd(k), w_L_cmd(k)] = inverse_kinematics(v_cmd(k), w_cmd(k));
end

figure('Name', 'Yörünge Planlama Karşılaştırması', 'Color', 'white');

subplot(2,2, [1 3]);

pathD_points = interpolate(pathDubins{1}, 0:0.1:pathLengthD);
plot(pathD_points(:,1), pathD_points(:,2), 'g--', 'LineWidth', 1.5); hold on;

plot(poses_interp(:,1), poses_interp(:,2), 'b-', 'LineWidth', 2);

legend('Dubins (Sadece İleri)', 'Reeds-Shepp (İleri/Geri)', 'Location', 'best');
title('Dubins vs Reeds-Shepp Yolları');
grid on; axis equal;
xlabel('X (m)'); ylabel('Y (m)');

quiver(startPose(1), startPose(2), cos(startPose(3)), sin(startPose(3)), 1, 'go', 'LineWidth', 2);
quiver(goalPose(1), goalPose(2), cos(goalPose(3)), sin(goalPose(3)), 1, 'rs', 'LineWidth', 2);

subplot(2,2,2);
plot(v_cmd, 'k', 'LineWidth', 1.5); hold on;
plot(w_cmd, 'm', 'LineWidth', 1.5);
title('Reeds-Shepp Robot Hızları');
legend('v (m/s)', 'w (rad/s)');
grid on;

subplot(2,2,4);
plot(w_R_cmd, 'r', 'LineWidth', 1); hold on;
plot(w_L_cmd, 'b', 'LineWidth', 1);
title('Gerekli Tekerlek Hızları');
legend('Sağ Teker', 'Sol Teker');
grid on;
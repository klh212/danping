-- 资讯
CREATE TABLE `news` (
  `id` BIGINT UNSIGNED NOT NULL AUTO_INCREMENT COMMENT '新闻主键ID',
  `title` VARCHAR(13) NOT NULL COMMENT '新闻标题',
  `description` TEXT COMMENT '新闻简介',
  `publisher` VARCHAR(7) NOT NULL COMMENT '发布者',
  `category` VARCHAR(20) NOT NULL COMMENT '影视资讯分类',
  `readCount` INT DEFAULT 0 COMMENT '阅读量',
  `image` VARCHAR(500) COMMENT '封面图片链接',
  `content` TEXT COMMENT '新闻详情内容',
  `createTime` DATETIME NOT NULL COMMENT '创建时间',
  `updateTime` DATETIME NOT NULL COMMENT '更新时间',
  PRIMARY KEY (`id`),
  INDEX idx_news_category (`category`),
  INDEX idx_news_createtime (`createTime`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='新闻表';

INSERT INTO `news` (`id`,`title`, `description`, `publisher`, `category`, `readCount`, `image`, `content`, `createTime`, `updateTime`)
VALUES
-- 科幻 7条 id1-7
(1,'流浪地球3定档','《流浪地球3》官宣上映，科幻特效全面升级','影视局','科幻',286541,'https://picsum.photos/id/101/500/375','郭帆导演透露，第三部将拓展宇宙文明设定，行星发动机危机迎来终极解决方案，片中新增多条外星支线剧情，预计明年春节档上线。','2023-08-01 12:00:00','2023-08-01 12:00:00'),
(2,'星际远征新片官宣','外星文明入侵，人类启动星际防御计划','外影讯','科幻',245610,'https://picsum.photos/id/102/500/375','影片讲述星际殖民冲突，顶级工业特效制作，引进版本一刀未剪，同步北美档期上映。','2023-08-02 09:15:00','2023-08-02 09:15:00'),
(3,'机甲战神续集杀青','巨型机甲对抗外星巨兽，打斗场面拉满','武影汇','科幻',112569,'https://picsum.photos/id/103/500/375','武打戏全部真人实拍，融合科幻机甲元素，少年战士守护地球。','2023-08-03 14:22:00','2023-08-03 14:22:00'),
(4,'月球基地危机上线','月球能源站失控，小队奔赴抢修','科幻台','科幻',196320,'https://picsum.photos/id/104/500/375','团队登陆月球修复反应堆，遭遇未知宇宙辐射危机。','2023-08-04 10:05:00','2023-08-04 10:05:00'),
(5,'时空穿梭短剧上新','实验装置失控，主角穿越平行时空','短剧场','科幻',178236,'https://picsum.photos/id/105/500/375','12集迷你短剧，多重时空反转，逻辑紧凑无注水。','2023-08-05 16:40:00','2023-08-05 16:40:00'),
(6,'火星移民纪录片','实拍模拟火星基地，还原移民日常','纪实台','科幻',87542,'https://picsum.photos/id/201/500/375','跟拍科研团队模拟火星生存，揭秘星际居住难题。','2023-08-06 08:30:00','2023-08-06 08:30:00'),
(7,'AI觉醒电影开机','人工智能产生自我意识，人类陷入危机','贺岁档','科幻',301258,'https://picsum.photos/id/107/500/375','明年春节档上映，探讨人工智能与人类共存议题。','2023-08-07 11:18:00','2023-08-07 11:18:00'),
-- 爱情 7条 id8-14
(8,'夏日暗恋网剧开播','高中生青涩心动，治愈校园爱情故事','新剧推','爱情',96741,'https://picsum.photos/id/110/500/375','剧集改编热门校园小说，无狗血虐恋，主打青春治愈日常。','2023-08-08 15:02:00','2023-08-08 15:02:00'),
(9,'古镇相遇爱情电影','男女主古镇偶遇，双向奔赴温柔治愈','剧讯社','爱情',196320,'https://picsum.photos/id/111/500/375','江南古镇取景，慢节奏描绘成年人温柔爱恋。','2023-08-09 13:50:00','2023-08-09 13:50:00'),
(10,'异地恋温情短剧','分隔两地情侣，坚守双向奔赴的爱意','短剧场','爱情',145892,'https://picsum.photos/id/112/500/375','聚焦异地心酸与温暖，真实戳中当代年轻人情感。','2023-08-10 09:45:00','2023-08-10 09:45:00'),
(11,'校园告白动画电影','少年鼓起勇气，向喜欢的女孩告白','动画屋','爱情',169423,'https://picsum.photos/id/113/500/375','3D合家欢动画，青涩初恋剧情适合全年龄观看。','2023-08-11 17:33:00','2023-08-11 17:33:00'),
(12,'都市相亲轻喜剧','职场男女相亲，从误会走到相爱','喜剧社','爱情',213650,'https://picsum.photos/id/114/500/375','轻松搞笑日常，展现当代都市相亲百态。','2023-08-12 10:28:00','2023-08-12 10:28:00'),
(13,'民国爱情剧集预热','乱世之中，才子佳人相守一生','古装馆','爱情',203785,'https://picsum.photos/id/115/500/375','民国背景爱情故事，家国与情爱双线并行。','2023-08-13 12:10:00','2023-08-13 12:10:00'),
(14,'海边重逢爱情短片','多年分离，海边重逢重拾年少心动','短片馆','爱情',124560,'https://picsum.photos/id/116/500/375','海边取景氛围感拉满，简短治愈初恋故事。','2023-08-14 09:22:00','2023-08-14 09:22:00'),
-- 动作 7条 id15-21
(15,'港风刑侦动作新片','老牌港星飙戏，实景爆破追逐大戏','港影圈','动作',145892,'https://picsum.photos/id/120/500/375','影片聚焦连环杀人悬案，大量实景爆破追逐戏份，老牌影帝同台飙戏，定档国庆院线。','2023-08-15 10:33:00','2023-08-15 10:33:00'),
(16,'硬核功夫武打电影','传统拳法对决，全程无特效替身','武影汇','动作',112569,'https://picsum.photos/id/121/500/375','武打戏全部真人实拍，武术指导全程跟组，讲述少年侠客闯荡江湖的复仇之路。','2023-08-16 11:55:00','2023-08-16 11:55:00'),
(17,'特战救援动作大片','特种兵深入险境，跨国营救人质','动作馆','动作',236900,'https://picsum.photos/id/122/500/375','海陆空多场景作战，战术动作写实，打斗紧凑刺激。','2023-08-17 08:44:00','2023-08-17 08:44:00'),
(18,'街头格斗动作短剧','地下擂台对决，拳拳到肉写实打斗','短剧场','动作',157830,'https://picsum.photos/id/123/500/375','多集擂台对抗剧情，无特效滤镜，还原真实格斗场面。','2023-08-18 13:22:00','2023-08-18 13:22:00'),
(19,'古装刺客动作电影','江湖刺客踏浪行，近身短打凌厉干净','武侠社','动作',186420,'https://picsum.photos/id/124/500/375','冷兵器近身缠斗，轻功打斗实拍，古风高燃动作片。','2023-08-19 09:10:00','2023-08-19 09:10:00'),
(20,'赛车竞速动作影片','山路极速漂移，全程惊险追逐戏份','竞速台','动作',201350,'https://picsum.photos/id/125/500/375','专业车手实拍竞速镜头，弯道漂移追逐紧张刺激。','2023-08-20 15:44:00','2023-08-20 15:44:00'),
(21,'反恐突袭动作续作','特警攻坚突袭，室内近身搏杀','外影讯','动作',268740,'https://picsum.photos/id/126/500/375','密闭空间巷战攻坚，枪械格斗戏份连贯高燃。','2023-08-21 12:06:00','2023-08-21 12:06:00'),
-- 其他 7条 id22-28
(22,'国漫封神第二部','封神动画续作，全新大战画面曝光','动漫台','其他',321045,'https://picsum.photos/id/205/500/375','制作团队耗时两年打磨剧情，新增梅山七怪独立篇章。','2023-08-22 14:11:00','2023-08-22 14:11:00'),
(23,'甄嬛传4K修复上线','清宫经典翻新，放出未删减对手戏','古装馆','其他',196320,'https://picsum.photos/id/131/500/375','时隔13年高清重制，同步上线幕后拍摄纪录片。','2023-08-23 08:44:00','2023-08-23 08:44:00'),
(24,'古装权谋剧放出预告','朝堂皇子争储，服化道还原历史','古装馆','其他',203785,'https://picsum.photos/id/132/500/375','参考正史史料创作，多条权谋故事线并行推进。','2023-08-24 13:22:00','2023-08-24 13:22:00'),
(25,'合家欢动画电影热映','低龄向温馨故事，适合全家观看','动画屋','其他',169423,'https://picsum.photos/id/133/500/375','小动物森林冒险，传递亲情勇气，无恐怖桥段。','2023-08-25 09:10:00','2023-08-25 09:10:00'),
(26,'贺岁喜剧电影正式开机','多位喜剧大咖，家庭爆笑温情故事','贺岁档','其他',301258,'https://picsum.photos/id/209/500/375','返乡过年家庭趣事，密集笑点搭配温暖内核。','2023-08-26 15:44:00','2023-08-26 15:44:00'),
(27,'影视行业纪实纪录片','跟拍剧组全年，曝光幕后真实日常','纪实台','其他',87542,'https://picsum.photos/id/135/500/375','记录演员、场务、导演全年拍摄辛酸点滴。','2023-08-27 11:33:00','2023-08-27 11:33:00'),
(28,'悬疑迷你短剧上新','多桩连环谜案，层层反转剧情紧凑','短剧场','other',178236,'https://picsum.photos/id/136/500/375','单元式悬疑案件，每集埋线索，结局多重反转。','2023-08-28 10:12:00','2023-08-28 10:12:00');

-- 用户
CREATE TABLE `user` (
  `id` INT UNSIGNED NOT NULL AUTO_INCREMENT COMMENT '用户主键ID',
  `username` VARCHAR(32) NOT NULL COMMENT '登录用户名，唯一',
  `password` VARCHAR(128) NOT NULL COMMENT '加密后的用户密码',
  `nickname` VARCHAR(32) NOT NULL DEFAULT '' COMMENT '用户昵称',
  `gender` TINYINT NOT NULL DEFAULT 0 COMMENT '性别：0未知 1男 2女',
  `bio` VARCHAR(255) NOT NULL DEFAULT '' COMMENT '个人简介',
  `avatar` VARCHAR(500) NOT NULL DEFAULT '' COMMENT '头像图片链接',
  `createTime` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updateTime` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '修改时间',
  PRIMARY KEY (`id`),
  UNIQUE INDEX `idx_username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户信息表';

-- 收藏表
CREATE TABLE `favorite` (
  `id` INT AUTO_INCREMENT NOT NULL COMMENT '收藏自增主键',
  `user_id` INT NOT NULL COMMENT '收藏用户ID，关联user表',
  `news_id` INT NOT NULL COMMENT '收藏影评/内容ID，关联news表',
  `createTime` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '收藏创建时间',
  `updateTime` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_user_content` (`user_id`,`news_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户收藏表';

--浏览历史表
CREATE TABLE `view_history` (
  `id` INT AUTO_INCREMENT NOT NULL COMMENT '浏览记录主键',
  `user_id` INT NOT NULL COMMENT '浏览用户ID，关联user表',
  `news_id` INT NOT NULL COMMENT '浏览新闻ID，关联news表',
  `createTime` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '浏览时间',
  `updateTime` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_user_news` (`user_id`,`news_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户新闻浏览历史表';
define m = Character(_("An"), color="#c8ffc8")
define s = Character(_("Me"), color="#c8c8ff")

default book = False

label start:

    scene bg start
    with fade

    "Bạn là linh hồn hộ vệ của một bạn nhỏ tên là Trần Hòa An."

    "Bạn phải ở bên cạnh Hòa An 24/7."

    "Bạn có khả năng điều khiển tâm trí con người trong thời gian ngắn."

    "Bạn đã hiểu rồi chứ?"

    menu:

        "Bạn đã hiểu rồi chứ?"

        "Rồi.":

            jump dream

        "Chưa.":

            jump later

label dream:

    scene bg dream
    with dissolve

    "Trần Hòa An đang là học sinh lớp 7. Vào buổi tối hôm nay, Hòa An sẽ gặp một cơn ác mộng."

    "Bạn sẽ hóa thân thành Hòa An trong mơ và trải nghiệm giấc mơ để giải cứu Hòa An."

    menu:

        "Bạn sẽ hóa thân thành Hòa An trong mơ và trải nghiệm giấc mơ để giải cứu Hòa An."

        "Tôi sẽ đi vào giấc mơ và giải cứu An.":

            jump go1

        "Không. Tôi sẽ túc trực bên cạnh An suốt đêm.":

            jump stay_away

label stay_away:

    scene bg stay_away
    with fade

    "An là cô bé ngoan."
    "An hay ngủ lúc 10 giờ tối theo đúng lời dặn của bố mẹ."
    "Chưa đến 10 giờ 30 phút, An đã chìm sâu vào giấc ngủ."
    "Tới 12 giờ đêm, đột nhiên trán An nóng bừng lên, tay chân đầy mồ hôi."

    menu:
        "An liên tục gọi: Cứu với. Cứu với..."

        "Nắm lấy tay An, thì thầm vào tai An: Không sao, bình tĩnh. Có ta ở đây rồi.":

            jump death1

        "Bối rối. Không biết nên làm gì. Không dám đụng chạm tới An.":

            jump live1

        "Quyết định đi vào giấc mơ để cứu An trong mơ.":

            jump go2

label death1:

    scene black
    with fade

    "An nắm chặt lấy tay bạn. Bạn thở phào nhẹ nhõm."

    "An không bao giờ tỉnh lại nữa. An qua đời trong lúc ngủ."

    return

label death2:

    scene bg death2_3
    with fade

    "Bạn nắm lấy tay An, cố bơi về phía con tàu."

    "Nhưng bạn không đủ sức lực. Bạn và An chết chìm giữa biển."

    return

label death3:

    scene bg death2_3
    with fade

    "Bạn không thể tìm thấy bất cứ thứ gì khác trong màn đêm đen kịt."

    "Cuối cùng, bạn và An nhận lấy cái chết giữa biển."

    return

label death4:

    scene bg death10
    with fade

    "Có tia sét đánh xuống nhà bạn."

    "Bạn mất ngay tại chỗ."

    return

label death5:

    scene bg death5
    with fade

    "Bạn nhớ ra bố có phòng đọc sách ở cuối nhà. Bạn vội chạy vào đó."

    "Xét đánh trúng căn phòng của bạn trên tầng hai."

    "Phòng đọc của bố bị rung lắc."

    "Bạn bị một quyển sách rơi trúng đầu, bất tỉnh."

    scene bg death5_2
    with dissolve

    "Căn nhà bị chập điện và bốc cháy."

    "Lửa lan đến phòng đọc sách, thiêu sống bạn ở trong đó."

    return

label death6:

    scene bg death10
    with fade

    "Vì đây là tầng 1, bạn quyết định thử thoát khỏi nhà bằng cửa thông khí."

    "Bạn thoát ra thành công nhưng bị sét đánh trúng, chết tại chỗ."

    return

label death7:

    scene bg eat2
    with fade

    "Cơn đau bụng sẽ tự qua đi thôi."

    scene black
    with dissolve

    "Bạn đau đến ngất lịm đi và chết vì bị dị ứng."

    return

label death8:

    scene bg death8_9
    with fade

    "Bạn chìm đắm trong những món ăn đẹp mắt."

    "Đột nhiên, bạn thấy đau bụng."

    "Bạn nôn ra những viên bi màu đỏ tươi."

    "Bạn ngã xuống, chết không nhắm mắt."

    return

label death9:

    scene bg death8_9
    with fade

    "Sảnh chính toàn là xác người và máu tươi"

    "Có một số vẫn còn sống sót, chưa lấy lại được tinh thần."

    "Bạn lùi lại, dẫm vào mấy viên bi đỏ trên sàn."

    "Bạn trượt chân, gáy đập thẳng vào tường."

    return

label death10:

    scene bg death10
    with fade

    "Phòng bạn ở trên tầng hai."

    "Vừa lên tới phòng, một tia sét đáng thẳng xuống phòng bạn."

    return

label live1:

    scene bg start
    with fade

    "An đột ngột vùng dậy. Cô bé bàng hoàng, òa khóc. Bố mẹ An chạy vào phòng ôm lấy An."

    "Dù không hiểu chuyện gì xảy ra nhưng bạn và An đã sống sót."

    return

label live2:

    scene bg live2
    with fade

    "Bạn ôm lấy An, ngất lịm đi."

    "Khi tỉnh dậy, bạn và An đã bước chân lên hòn đảo hoang gần đó."

    "Cả hai đã giữ được mạng sống."

    return

label live3:

    scene bg live3
    with fade

    "Trời đang mưa."

    "Bạn chạy đi trong cơn mưa và tới nhà một người họ hàng gần đó."

    "Mặc dù lên cơn sốt cao, nhưng bạn và Hòa An đã sống sót."

    return

label live4:

    scene bg live4
    with fade

    "Cửa nhà vệ sinh ngăn chặn khói lửa bay vào."

    "Bạn trụ được cho tới khi cảnh sát xuất hiện."

    return

label live5:

    scene bg live5
    with fade

    "Cô bán quán rất nhiệt tình. Món ăn rất ngon."

    "Bạn phục hồi năng lượng rồi tiếp tục càn quét khu mua sắm."

    "Cả hai bình yên cho tới khi Hòa An tỉnh dậy."

    return

label live6:

    scene bg live6
    with fade

    "Bạn trở lại căn phòng mình ở ban đầu, ngồi yên trong đó mặc kệ bên ngoài có như thế nào."

    "Con tàu sống sót được sau giông bão."

    "Bạn lênh đênh trên biển cho tới khi Hòa An tỉnh dậy."

    return

label live7:

    scene bg live7
    with fade

    "Bạn đi xuống khu điều khiển, cố gắng đưa con tàu trở về bờ."

    "Tuy nhiên, bạn không biết cách lái tàu và khiến cho phòng điều khiển bị hỏng."

    "Chẳng sao cả. Vì con tàu vẫn sống sót qua giông bão, Hòa An đã tỉnh dậy."

    return

label live8:

    scene bg live8
    with fade

    "Bạn phát hiện có ánh đèn từ ngọn hải đăng cách đó khá xa."

    "Bạn đánh liều nhảy xuống biển. Bạn ngất lịm đi trong biển."

    "Hòa An tỉnh dậy. Bạn sống sót. Thật là kì tích nhưng bạn đã sống sót."

    return

label live9:

    scene bg live9
    with fade

    "Bạn bước vào quán ăn gần đó, vừa thưởng thức đồ ăn vừa chiêm ngưỡng con tàu."

    return

label live10:

    scene bg live10
    with fade

    "Căn nhà bị chập điện, lửa bùng lên, nhanh chóng lan ra khắp nhà."

    "Bạn sợ hãi chạy vội ra khỏi nhà, sang nhà bên cạnh cầu cứu."

    "Cứu hỏa đến ngay sau đó. Bạn được cứu sống."

    return

label try1:

    scene bg try1
    with fade

    menu:

        "Bạn phát hiện ngọn đèn hải đăng ở một nơi xa ngược hướng với con tàu."

        "Bơi về phía ngọn hải đăng.":

            jump live2

        "Phớt lờ ngọn hải đăng và tìm kiếm sự trợ giúp khác.":

            jump death3

label try2:

    scene bg try2_3
    with fade

    "Bạn quyết định ở nhà học bài."
    "Gia đình của bạn đã đi du lịch xa nên trong nhà chỉ còn mình bạn."
    "Phòng của bạn ở tầng hai."

    scene bg try2
    with fade

    "Trời bắt đầu đổ cơn mưa. Mưa càng lúc càng nặng hạt."
    "Tự dưng bạn muốn ăn gì đó."

    menu:

        "Bạn có muốn xuống bếp kiếm đồ ăn không?"

        "Không.":

            jump death4

        "Có.":

            jump eat1

label try3:

    scene bg try3_3
    with fade

    "Bạn sợ hãi, vội chạy vào nhà tắm, đóng kín cửa lại."

    "Bạn ngồi yên trong bồn tắm."

    "Căn nhà bị chập điện và bốc cháy. Bạn ngửa được thoang thoảng mùi khói và cảm nhận được lửa đang đến gần."

    "Bạn quyết định:"

    menu:

        "Bạn quyết định:"

        "Mở cửa sổ thông khí và chui ra ngoài.":

            jump death6

        "Ngồi yên.":

            jump live4

label try4:

    scene bg try4
    with fade

    "Hôm nay phải đi chơi quanh tỉnh H, đồng thời thám thính tình hình luôn."

    "Bạn ghé vào một khu chợ đêm. Bạn mua sạch số tiền mình đang có."

    "Bạn nhìn thấy quán đậu xanh dựng kế bên quán bánh đa nước."

    "Bạn sẽ chọn:"

    menu:

        "Bạn sẽ chọn:"

        "Bánh tráng nướng.":

            jump eat2

        "Đậu xanh.":

            jump live5

label try5:

    scene bg try5
    with fade

    "Bạn được đưa đi cấp cứu."
    "Bạn truyền nước suốt đêm trong bệnh viện."
    "Bạn đau đớn, mệt mỏi. Tầm nhìn bị thu hẹp lại."

    scene bg try5_2
    with fade

    "Bỗng nhiên, khóe mắt bạn xuất hiện chiếc đồng hồ."

    scene bg try5_3
    with dissolve

    "Cơn đau lập tức biến mất. Bạn được đưa đến một không gian trắng xóa."
    "Đây là nhánh thời gian."
    "Những câu chuyện trên nhánh cây chính là những giấc mơ mà Hòa An sẽ phải trải qua trong tương lai."
    "Bạn chạm vào nhánh cây."
    "Xuất hiện ba sự lựa chọn."
    "Bạn chọn:"

    menu:
        "Bạn chọn:"
        "Một.":
            jump open1
        "Hai.":
            jump open2
        "Ba.":
            jump open3

label try6:

    scene bg try6
    with fade

    "Lác đác vài người đã đứng thẫn thờ trên khoang tàu."
    "Tàu Dương Cầm đã trôi ra giữa biển từ bao giờ."
    "Điện thoại mất sóng, không thể liên lạc được."
    "Sóng biển dữ tợn bao vây tứ phía."
    "Bạn quyết định:"

    menu:
        "Bạn quyết định:"
        "Trở lại căn phòng vừa nãy.":
            jump live6
        "Tìm phòng điều khiển":
            jump live7
        "Tìm kiếm sự trợ giúp từ nơi khác":
            jump live8

label go1:

    scene bg go1
    with fade

    "Bạn hóa thân thành một sinh viên đại học ngành Địa Lý tên Trần Hòa An."
    "Quê bạn ở tỉnh H, trùng hợp rằng tối hôm đó sẽ tổ chức một bữa tiệc cho người dân trên con tàu mới xây."
    "Tàu Dương Cầm."
    "Bạn nhìn thấy tấm vé lên tàu trên bàn học."

    menu:
        "Bạn quyết định:"
        "Hôm nay bạn sẽ không lên tàu mà ở nhà học bài.":
            jump try2
        "Bạn sẽ đi chơi quanh tỉnh H thay vì lên tàu.":
            jump try4
        "Lên tàu. Dù sao cũng đã mất tiền mua vé rồi.":
            jump go3

label go2:

    scene bg go2_1
    with fade

    "Bạn đột nhiên xuất hiện trong không trung, rơi xuống biển. Sấm chớp đùng đoàng. Có con tàu khổng lồ đang dập dềnh giữa biển."
    "Bạn rơi xuống biển và thấy An đang chấp chới trong nước. Bạn nắm lấy tay An rồi cố gắng bay lên."

    menu:
        "Bạn nhận ra mình không thể bay được."
        "Bơi về phía con tàu.":
            jump death2
        "Tìm kiếm sự giúp đỡ nào khác ngoại trừ con tàu.":
            jump try1

label go3:

    scene bg go3
    with fade

    "Tàu Dương Cầm mới được hoàn thành cách đây vài tuần. Hiện là địa điểm hút khách của tỉnh H."

    "Bạn đã đứng trước con tàu. Bạn trố mắt trước độ sang trọng mà ngay cả trong thực tế bạn cũng chưa từng trông thấy."

    "Bạn quyết định:"

    menu:

        "Bạn quyết định:"

        "Đi tới sảnh chính.":

            jump go4

        "Đi ra khoang tàu.":

            jump go5

label go4:

    scene bg go4_2
    with fade

    "Ở sảnh chính bày rất nhiều đồ ăn thơm ngon và đẹp mắt."
    "Dù không ngửi thấy mùi gì nhưng bạn chảy hết nước miếng vì thèm thuồng."
    "Bạn có ăn đồ ăn ở sảnh không?"
    menu:
        "Bạn có ăn đồ ăn ở sảnh không?"
        "Có.":

            jump death8

        "Không.":

            jump go6

label go5:

    scene bg go5_1
    with fade

    "Khung cảnh về đêm ở tỉnh H thật lộng lẫy. Ngọn gió nhẹ thổi qua tóc.
    Bạn thích thú nán lại bên khoang một chút trước khi vào trong."
    "Một vài hạt mưa lấm tấm rơi trên sàn."
    "Mưa nặng hạt dần. Bạn hơi khó chịu vì mất hứng."
    "Bạn quyết định:"
    menu:
        "Bạn quyết định:"
        "Đi về cho an toàn.":

            jump go8

        "Tìm khoang trống để nghỉ ngơi.":

            jump go6

label go6:

    scene bg go6_1
    with fade

    "Bạn đi tìm một cabin và đánh một giấc."
    "Rầm!"
    "Bạn bị đánh thức bởi tiếng rầm phát ra từ phòng bên."

    scene bg go6_2
    with fade

    "Bạn bực mình vì bị làm phiền. Bạn liền đứng lên, đi sang phòng bên cạnh khiến nại."
    "Tình cờ rằng ông chú ở cabin gần đó cũng chung mục đích với bạn."
    "Ông chú mở cửa phòng và trông thấy bốn cái xác lớn nằm lê lết trong phòng.
    Máu nhuộm đỏ sàn cabin, tanh nồng xộc thẳng vào mũi."
    "Ông chú đi bên cạnh vội vã chạy đến xem tình hình."
    "Nhưng chỉ vừa mới lật cái xác lên, miệng ông chú đã nôn ra máu cùng với những viên bi đỏ tươi."
    "Bạn đứng chết trân tại đó. Một nhóm du khách khác vội kéo đến xem tình hình. Bạn bừng tỉnh, vội chạy đi."
    "Khắp nơi toàn là máu và xác người."
    "Bạn sợ hãi, vội chạy tới:"
    menu:

        "Bạn sợ hãi, vội chạy tới:"  
        "Sảnh chính.":

            jump death9      

        "Khoang tàu.":

            jump try6

label go7:

    scene bg go7
    with fade

    "Bạn bước vào nhà, nhận ra nhà bị mất điện."
    "Bạn không để ý lắm."
    "Bạn chọn:"
    menu:
        "Bạn chọn:"
        "Lên phòng bạn ở trên tầng hai.":

            jump death10

        "Ngồi lại phòng bếp lấy sức.":

            jump live10    

label go8:

    scene bg go8
    with fade

    "Mưa ở biển không phải điềm lành một chút nào."
    "Bạn bỏ về."
    "Nhưng nghĩ kĩ lại, đường về nhà khá xa."
    "Bạn sẽ:"
    menu:
        "Bạn sẽ:"
        "Đi tới quán ăn gần đó.":

            jump live9

        "Đi thẳng về nhà.":

            jump go7

label eat1:

    scene bg eat1
    with fade

    "Bạn bước xuống bếp tìm đồ ăn."

    "Bạn vừa mở tủ lạnh thì đột nhiên nhà mất điện."

    "Bạn bỗng thấy điềm chẳng lành."

    "Bạn sẽ làm gì?"

    menu:

        "Bạn sẽ làm gì?"

        "Chạy ra khỏi nhà.":

            jump live3

        "Chạy vào nhà tắm.":

            jump try3

        "Chạy vào phòng đọc sách của bố.":

            jump death5

        "Chạy lên phòng học của bạn.":

            jump death6

label eat2:

    scene bg eat2
    with fade

    "Bạn ăn vào và bị đau bụng."
    "Trong bánh tráng nướng dường như có thành phần dị ứng với bạn."
    "Bạn chọn:"

    menu:
        "Bạn chọn:"
        "Gọi cấp cứu.":
            jump try5
        "Kệ nó.":
            jump death7

label open1:

    scene bg open1
    with fade

    "Chỉ cần bạn tìm được đồng hồ trong giấc mơ.
    Bạn sẽ chiến thắng và giải cứu được Hòa An."

    return

label open2:

    scene bg open2
    with fade

    "Sẽ có một nhân vật xuất hiện trong cuộc đời Hòa An."
    "Cô bé ấy tên là Hoa Thương."
    "Hoa Thương là ngôi sao may mắn của Hòa An.
    Hãy nhớ kĩ điều này."

    return

label open3:

    scene bg open3
    with fade

    "Chỉ cần bạn giữ được mạng cho tới khi Hòa An tỉnh lại.
    Bạn và Hòa An sẽ sống sót."
    "Ngoài ra, bạn có thể chọn cách nhanh hơn là tự sát."
    "Hòa An sẽ sống sót qua giấc mơ đó, nhưng bạn sẽ game over."

    return

label later:

    scene black
    with dissolve

    "Có vẻ bạn chưa sẵn sàng cho trò chơi rồi."

    "Vậy thì hẹn gặp lại lần sau nhé."

    "{b}Bai bai.{/b}"

    return